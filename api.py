from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Configuração do Banco de Dados
Base = declarative_base()
class Livro(Base):
    __tablename__ = 'livros'
    id = Column(Integer, primary_key=True)
    titulo = Column(String, unique=True)
    preco = Column(String)

engine = create_engine('sqlite:///meus_dados.db')
Session = sessionmaker(bind=engine)

# 2. Inicializando a API
app = FastAPI(title="Trimon Data API")

# 3. Criando o Endpoint (A Rota)
@app.get("/livros")
def listar_livros():
    session = Session()
    livros_db = session.query(Livro).all()
    session.close()
    
    resultados = []
    for livro in livros_db:
        resultados.append({
            "id": livro.id,
            "titulo": livro.titulo,
            "preco": livro.preco
        })
        
    return {"total": len(resultados), "dados": resultados}
