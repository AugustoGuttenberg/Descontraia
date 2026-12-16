from app import app, db
from app.routes import homepage

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # cria a tabela "usuarios" só se ela ainda não existir
    app.run(debug=True)