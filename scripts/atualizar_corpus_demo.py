"""
Atualiza o sistema da DEMONSTRACAO com as resolucoes publicadas depois do congelamento do corpus.

O corpus dos experimentos (data/legislacao/, 936 resolucoes coletadas de 02/06 a 08/06/2026, hash
em data/corpus_release.json) NAO e alterado: os resultados, as planilhas de anotacao e as respostas
da geracao dependem dele. As resolucoes novas ficam em data/legislacao_atualizacao/ e vao para um
banco separado (tcc_rag_demo), copia do banco principal (tcc_rag) mais os documentos novos.

Uso:
  python scripts/atualizar_corpus_demo.py baixar     # baixa o que esta no portal e nao esta no corpus
  python scripts/atualizar_corpus_demo.py indexar    # cria tcc_rag_demo (se nao existir) e indexa as novas
  python scripts/evaluate.py --db tcc_rag_demo --csv data/ablacoes/demo_atualizado_resultados.csv \
      --json data/ablacoes/demo_atualizado_resumo.json
  python scripts/atualizar_corpus_demo.py comparar   # compara com a avaliacao oficial (mesmo teste da ablacao)

Para a demonstracao usar o banco atualizado, suba o backend com DB_NAME=tcc_rag_demo
(no PowerShell: $env:DB_NAME = "tcc_rag_demo" antes do uvicorn).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import date
from pathlib import Path

import psycopg

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from src import config  # noqa: E402

CORPUS_MANIFEST = config.DATA_LEGISLACAO / "manifest.json"
NOVAS_DIR = ROOT / "data" / "legislacao_atualizacao"
NOVAS_MANIFEST = NOVAS_DIR / "manifest.json"
DB_PRINCIPAL = config.DB["dbname"] if config.DB["dbname"] != "tcc_rag_demo" else "tcc_rag"
DB_DEMO = "tcc_rag_demo"


def _ler_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def baixar() -> None:
    import scrape_legislacao as s

    NOVAS_DIR.mkdir(parents=True, exist_ok=True)
    congelado = _ler_json(CORPUS_MANIFEST)
    novas = _ler_json(NOVAS_MANIFEST)

    docs = s._fetch_doc_list()
    faltando = [d for d in docs if f"R_{d['ano']}_{d['numero'].zfill(4)}" not in congelado]
    print(f"{len(faltando)} resolucoes no portal fora do corpus congelado.")

    baixadas = erros = 0
    for d in sorted(faltando, key=lambda d: (d["ano"], int(d["numero"]))):
        chave = f"R_{d['ano']}_{d['numero'].zfill(4)}"
        if chave in novas:
            continue
        print(f"  {d['numero']}/{d['ano']} ({d['data_doc']})")
        texto = s._fetch_text(d["numero"], d["ano"], d["data_doc"])
        if texto:
            nome = f"resolucao_{d['ano']}_{d['numero'].zfill(4)}.txt"
            (NOVAS_DIR / nome).write_text(texto, encoding="utf-8")
            novas[chave] = {
                "filename": nome, "numero": d["numero"], "ano": d["ano"], "data_doc": d["data_doc"],
                "chars": len(texto), "coletado_em": date.today().isoformat(),
            }
            NOVAS_MANIFEST.write_text(json.dumps(novas, ensure_ascii=False, indent=2), encoding="utf-8")
            baixadas += 1
        else:
            erros += 1
        time.sleep(s.POLITE_DELAY)

    print(f"Baixadas: {baixadas} | Erros: {erros} | Total em {NOVAS_DIR.name}: {len(novas)}")


def _garantir_banco_demo() -> None:
    admin = psycopg.connect(**{**config.DB, "dbname": "postgres"}, autocommit=True)
    existe = admin.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_DEMO,)).fetchone()
    if not existe:
        print(f"Criando {DB_DEMO} como copia de {DB_PRINCIPAL} (o backend precisa estar parado)...")
        try:
            admin.execute(f"CREATE DATABASE {DB_DEMO} TEMPLATE {DB_PRINCIPAL}")
        except psycopg.errors.ObjectInUse:
            admin.close()
            sys.exit(f"Ha conexoes abertas em {DB_PRINCIPAL}: pare o backend e rode de novo.")
    admin.close()


def indexar() -> None:
    from src import db
    from src.chunk import chunk_all
    from src.embeddings import embed_passages

    txts = sorted(NOVAS_DIR.glob("resolucao_*.txt"))
    if not txts:
        sys.exit("Nenhuma resolucao nova em data/legislacao_atualizacao/. Rode 'baixar' antes.")

    _garantir_banco_demo()
    chunks = chunk_all([NOVAS_DIR])
    print(f"{len(chunks)} chunks de {len(txts)} resolucoes novas; gerando embeddings...")
    vetores = embed_passages([c.text for c in chunks])

    conn = db.connect(DB_DEMO)
    db.init_schema(conn)
    inseridos = db.insert_chunks(conn, chunks, vetores)
    total = db.count_chunks(conn)
    n_docs = conn.execute("SELECT COUNT(DISTINCT source) FROM chunks").fetchone()[0]
    conn.close()
    print(f"{inseridos} chunks inseridos em {DB_DEMO}. Total: {total} chunks de {n_docs} documentos.")


def comparar() -> None:
    """Compara a avaliacao no banco da demo com a oficial (mesmo teste da ablacao do chunk).

    Antes: python scripts/evaluate.py --db tcc_rag_demo
             --csv data/ablacoes/demo_atualizado_resultados.csv --json data/ablacoes/demo_atualizado_resumo.json
    """
    from comparar_ablacao import BASE_CSV, METHODS, comparar as comparar_rr, ler_csv, metricas

    abl_dir = ROOT / "data" / "ablacoes"
    base, demo = ler_csv(BASE_CSV), ler_csv(abl_dir / "demo_atualizado_resultados.csv")
    if set(base) != set(demo):
        sys.exit("as consultas diferem entre as duas avaliacoes")
    ids = sorted(base)
    lb, ld = [base[i] for i in ids], [demo[i] for i in ids]
    saida = {
        "descricao": "avaliacao no banco da demo (corpus congelado + resolucoes posteriores) x avaliacao oficial",
        "n_consultas": len(ids),
        "documentos": {"oficial": 936, "demo": 936 + len(list(NOVAS_DIR.glob("resolucao_*.txt")))},
        "global": {"oficial": {m: metricas(lb, m) for m in METHODS}, "demo": {m: metricas(ld, m) for m in METHODS}},
        "comparacoes": comparar_rr(lb, ld),
        "por_tipo": {t: comparar_rr([r for r in lb if r["type"] == t], [r for r in ld if r["type"] == t])
                     for t in sorted({r["type"] for r in lb})},
    }
    destino = abl_dir / "comparacao_demo_atualizado.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=2), "utf-8")
    print(f"{'metodo':6} {'oficial':>8} {'demo':>8} {'delta':>7} {'p Holm':>7}  melhora/piora/empate")
    for c in saida["comparacoes"]:
        print(f"{c['metodo']:6} {c['mrr_base']:8.3f} {c['mrr_ablacao']:8.3f} {c['delta_mrr']:+7.3f} "
              f"{c['p_mrr_holm']:7.3f}  {c['melhora']}/{c['piora']}/{c['empates']}")
    print(f"gravado: {destino.relative_to(ROOT)}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("etapa", choices=["baixar", "indexar", "comparar"])
    args = ap.parse_args()
    {"baixar": baixar, "indexar": indexar, "comparar": comparar}[args.etapa]()


if __name__ == "__main__":
    main()
