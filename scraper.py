import asyncio
import httpx
from bs4 import BeautifulSoup
import time

# --- NOVO: Importações do SQLAlchemy ---
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# --- NOVO: Criando a "Tabela" no Banco de Dados ---
Base = declarative_base()

class Livro(Base):
    __tablename__ = 'livros'
    id = Column(Integer, primary_key=True)
    titulo = Column(String, unique=True) # unique=True impede salvar o mesmo livro duas vezes
    preco = Column(String)

# Cria o arquivo do banco de dados chamado "meus_dados.db" na sua pasta
engine = create_engine('sqlite:///meus_dados.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
# ----------------------------------------

async def coletar_dados_da_pagina(cliente, url):
    try:
        resposta = await cliente.get(url)
        resposta.raise_for_status()
        soup = BeautifulSoup(resposta.text, 'html.parser')
        itens = soup.find_all('article', class_='product_pod')
        
        resultados = []
        for item in itens:
            titulo = item.h3.a['title']
            preco = item.find('p', class_='price_color').text
            resultados.append({'titulo': titulo, 'preco': preco})
            
        return resultados
    except Exception as e:
        print(f"❌ Erro ao coletar {url}: {e}")
        return []

async def main():
    urls = [
        "http://books.toscrape.com/catalogue/page-1.html",
        "http://books.toscrape.com/catalogue/page-2.html",
        "http://books.toscrape.com/catalogue/page-3.html"
    ]
    
    inicio = time.time()
    async with httpx.AsyncClient() as cliente:
        tarefas = [coletar_dados_da_pagina(cliente, url) for url in urls]
        resultados_brutos = await asyncio.gather(*tarefas)
    
    dados_finais = [item for sublista in resultados_brutos for item in sublista]
    fim = time.time()
    
    print(f"\n🚀 Extração concluída em {fim - inicio:.2f} segundos!")
    
    # --- NOVO: Salvando os dados com SQLAlchemy ---
    print("💾 Verificando e salvando no banco de dados...")
    session = Session()
    livros_salvos = 0
    
    for item in dados_finais:
        # Tenta achar o livro no banco antes de salvar (regra de Upsert básica)
        existe = session.query(Livro).filter_by(titulo=item['titulo']).first()
        
        if not existe:
            novo_livro = Livro(titulo=item['titulo'], preco=item['preco'])
            session.add(novo_livro)
            livros_salvos += 1
            
    session.commit() # Confirma a gravação
    session.close()
    
    print(f"✅ {livros_salvos} novos livros foram inseridos no banco de dados!")

if __name__ == "__main__":
    asyncio.run(main())
import asyncio
import httpx
from bs4 import BeautifulSoup
import time

async def coletar_dados_da_pagina(cliente, url):
    try:
        resposta = await cliente.get(url)
        resposta.raise_for_status()
        soup = BeautifulSoup(resposta.text, 'html.parser')
        itens = soup.find_all('article', class_='product_pod')
        
        resultados = []
        for item in itens:
            titulo = item.h3.a['title']
            preco = item.find('p', class_='price_color').text
            resultados.append({'titulo': titulo, 'preco': preco})
            
        print(f"✅ {len(resultados)} itens coletados de: {url}")
        return resultados
    except Exception as e:
        print(f"❌ Erro ao coletar {url}: {e}")
        return []

async def main():
    urls = [
        "http://books.toscrape.com/catalogue/page-1.html",
        "http://books.toscrape.com/catalogue/page-2.html",
        "http://books.toscrape.com/catalogue/page-3.html"
    ]
    
    inicio = time.time()
    async with httpx.AsyncClient() as cliente:
        tarefas = [coletar_dados_da_pagina(cliente, url) for url in urls]
        resultados_brutos = await asyncio.gather(*tarefas)
    
    dados_finais = [item for sublista in resultados_brutos for item in sublista]
    fim = time.time()
    
    print(f"\n🚀 Extração concluída em {fim - inicio:.2f} segundos!")
    print(f"📊 Total de registros coletados: {len(dados_finais)}")
    print("\nExemplo dos 3 primeiros:")
    print(dados_finais[:3])

if __name__ == "__main__":
    asyncio.run(main())

