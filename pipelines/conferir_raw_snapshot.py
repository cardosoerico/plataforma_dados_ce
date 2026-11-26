import json 
from pathlib import Path
import os
import boto3
from dotenv import load_dotenv

load_dotenv()
S3_BUCKET = os.getenv("S3_BUCKET")


EXTRAIDO_EM = "2026-11-10"
FONTES = ["recursos_recebidos", "emendas"]
cliente_s3 = boto3.client("s3")

def listar_chaves(prefixo): 
    chaves = set()
    paginador = cliente_s3.get_paginator("list_objects_v2")
    for pagina in paginador.paginate(Bucket=S3_BUCKET, Prefix=prefixo):
        for objeto in pagina.get("Contents", []):
            chaves.add(objeto["Key"])
        return chaves

def contagem_por_periodo(fonte): 
    pasta = Path(__file__).parents[1] / "data" / "raw" / fonte
    contagem = {}
    for arquivo in sorted(pasta.glob("*_pagina_*.json")):
        mes = arquivo.name.split("_pagina_")[0]
        registros = json.loads(arquivo.read_text(encoding="utf-8")) #json já converte json em text
        if mes not in contagem: 
            contagem[mes] = {"paginas": 0, "registros": 0}
        contagem[mes]["paginas"] +=1
        contagem[mes]["registros"] += len(registros)
    return contagem 

def montar_manifesto(fonte, periodo, numeros):
    return {
        "fonte": fonte, 
        "periodo": periodo, 
        "extraido_em": EXTRAIDO_EM,
        "paginas": numeros["paginas"],
        "registros": numeros["registros"]
    }

def chave_do_manifesto(fonte, periodo):
    ano = periodo[:4]
    return f"raw/{fonte}/ano={ano}/extraido_em={EXTRAIDO_EM}/manifesto_{periodo}.json"

def planejar_envio(fonte, existentes):
    pasta = Path(__file__).parents[1] / "data" / "raw" / fonte
    a_enviar = []
    for arquivo in sorted(pasta.glob("*_pagina_*.json")):
        ano = arquivo.name[:4]
        chave = f"raw/{fonte}/ano={ano}/extraido_em={EXTRAIDO_EM}/{arquivo.name}"
        if chave not in existentes:
            a_enviar.append((arquivo, chave))
    return a_enviar

if __name__ == "__main__":
    existentes = {"raw/emendas/ano=2026/extraido_em=2026-11-10/2026_pagina_0001.json"}
    for fonte in FONTES:
        a_enviar = planejar_envio(fonte, existentes)
        print(fonte, "a enviar:", len(a_enviar))
        print(a_enviar[0][1] if a_enviar else "nada a enviar")