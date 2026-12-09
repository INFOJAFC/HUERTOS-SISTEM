--Creacion de la base de datos Sistema de Gestion de Huertos Urbanos
CREATE DATABASE gestion_huertos;
USE gestion_huertos;

--1. Registrar huertos, parcelas y tipos de cultivos
--registro HUERTOS
CREATE TABLE huerto (
    id_huerto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    ubicacion VARCHAR(150) NOT NULL,
    superficie_total DECIMAL(10,2) NOT NULL
);

--registro PARCELA
CREATE TABLE parcela (
    id_parcela INT AUTO_INCREMENT PRIMARY KEY,
    id_huerto INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    superficie DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_huerto) REFERENCES huerto(id_huerto)
);

--registro CULTIVO
CREATE TABLE cultivo (
    id_cultivo INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(200),
    temporada VARCHAR(50)
);

--registro SIEMBRA
CREATE TABLE siembra (
    id_siembra INT AUTO_INCREMENT PRIMARY KEY,
    id_parcela INT NOT NULL,
    id_cultivo INT NOT NULL,
    fecha_siembra DATE NOT NULL,
    cantidad INT NOT NULL,
    unidad VARCHAR(15) NOT NULL DEFAULT 'semillas',
    fecha_estimada_cosecha DATE,

    estado ENUM(
        'sembrado',
        'en_crecimiento',
        'cosechado'
    ) NOT NULL DEFAULT 'sembrado',

    FOREIGN KEY (id_parcela) REFERENCES parcela(id_parcela),

    FOREIGN KEY (id_cultivo) REFERENCES cultivo(id_cultivo)
);

--registro COSECHA
CREATE TABLE cosecha (
    id_cosecha INT AUTO_INCREMENT PRIMARY KEY,
    id_siembra INT NOT NULL,
    fecha_cosecha DATE NOT NULL,
    cantidad_cosechada DECIMAL(10,2) NOT NULL,
    unidad VARCHAR(15) NOT NULL DEFAULT 'kg',
    observaciones VARCHAR(255),

    FOREIGN KEY (id_siembra)
        REFERENCES siembra(id_siembra)
);


CREATE TABLE historial_estado_siembra (
    id_historial INT AUTO_INCREMENT PRIMARY KEY,
    id_siembra INT NOT NULL,
    estado_anterior VARCHAR(20),
    estado_nuevo VARCHAR(20) NOT NULL,
    fecha_cambio DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (id_siembra)
        REFERENCES siembra(id_siembra)
);
