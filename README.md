#SISTEMA DE GESTION DE HUERTOS URBANOS

## Configuracion local

### Base de datos MySQL/MariaDB en XAMPP

1. Inicia **Apache** y **MySQL** desde el panel de XAMPP.
2. Abre phpMyAdmin (`http://localhost/phpmyadmin`) e importa `database/backup_huerto_bd.sql`. El respaldo crea y contiene la base `huerto_bd`, que coincide con los modelos de `backend/models.py`.
3. En la raiz del proyecto, copia `.env.example` como `.env` y ajusta `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` y `DB_NAME` a tu instalacion. En XAMPP, el usuario suele ser `root`, la direccion `127.0.0.1` y el puerto `3306`; usa la contrasena configurada para tu servidor.
4. Cambia `JWT_SECRET_KEY` por una clave aleatoria privada. No compartas ni subas `.env` al repositorio.
5. Desde la raiz del proyecto, instala las dependencias y ejecuta la API:

   ```powershell
   .\env\Scripts\python.exe -m pip install -r .\backend\requirements.txt
   Push-Location .\backend
   ..\env\Scripts\python.exe app.py
   ```

La conexion se configura en `backend/config.py`; `backend/extensions.py` inicializa SQLAlchemy y `backend/models.py` define las tablas que usan las rutas. No necesitas cambiar `siembras.py` para conectar la base.

> `gestion_huertos.sql` es un esquema anterior y no coincide con los modelos actuales. Para esta version, importa el respaldo `database/backup_huerto_bd.sql` o verifica que tu propia base tenga las tablas y columnas definidas en `backend/models.py`.

## Cuenta de prueba

| Cuenta | Correo | Contraseña | Rol |

| Administrador | admin@huertos.com | admin123 | admin |

Son cuentas de práctica, creadas solo para probar el sistema.
