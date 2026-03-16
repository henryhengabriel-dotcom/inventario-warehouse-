from dotenv import load_dotenv
import os





load_dotenv()
class Config:
    user=os.getenv('DB_USER')
    password=os.getenv('DB_PASSWORD')
    root=os.getenv('DB_HOST')
    port=os.getenv('DB_PORT')   
    secret_key=os.getenv('SECRET_KEY')
    flask_env=os.getenv('FLASK_ENV')
    db_name=os.getenv('DB_NAME')






    secret_key=secret_key
    flask_env=flask_env
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{user}:{password}@{root}:{port}/{db_name}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False


