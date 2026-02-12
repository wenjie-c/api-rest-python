from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url = "mariadb://invitado:1234@localhost:3306/Products"
# La conexion se hace mediante una url, al que le pasamos el nombre de la base de datos, el nombre de usuario y la contraseña separado pore dos puntos, la dirección junto al puerto y finalmente el nomrbe de la base de datos.
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, bind=engine)