-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 09, 2026 at 05:47 AM
-- Server version: 10.11.19-MariaDB
-- PHP Version: 8.3.37

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `huerto_bd`
--

-- --------------------------------------------------------

--
-- Table structure for table `cosechas`
--

CREATE TABLE `cosechas` (
  `id` int(11) NOT NULL,
  `siembra_id` int(11) NOT NULL,
  `fecha_cosecha` date NOT NULL,
  `cantidad_kg` decimal(10,2) NOT NULL,
  `observaciones` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cosechas`
--

INSERT INTO `cosechas` (`id`, `siembra_id`, `fecha_cosecha`, `cantidad_kg`, `observaciones`) VALUES
(1, 1, '2026-11-02', 8.50, 'Buena calidad'),
(2, 5, '2026-12-08', 5.50, 'Cosecha de prueba'),
(3, 1, '2026-12-08', 2.00, ''),
(4, 1, '2026-12-08', 2.00, ''),
(6, 7, '2026-12-08', 0.01, ''),
(7, 8, '2026-12-08', 4.00, '');

-- --------------------------------------------------------

--
-- Table structure for table `cultivos`
--

CREATE TABLE `cultivos` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `tipo` varchar(50) NOT NULL,
  `dias_cosecha` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cultivos`
--

INSERT INTO `cultivos` (`id`, `nombre`, `tipo`, `dias_cosecha`) VALUES
(1, 'Lechuga', 'Hortaliza de hoja', 60),
(2, 'Tomate', 'Hortaliza de fruto', 90),
(3, 'Zanahoria', 'Raíz', 80),
(4, 'Cebolla', 'Bulbo', 120),
(6, 'ACELGA', 'HOJA', 60);

-- --------------------------------------------------------

--
-- Table structure for table `huertos`
--

CREATE TABLE `huertos` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `ubicacion` varchar(150) NOT NULL,
  `descripcion` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `huertos`
--

INSERT INTO `huertos` (`id`, `nombre`, `ubicacion`, `descripcion`) VALUES
(1, 'Huerto zona NORTE', 'Zona Central', 'Huerto principal'),
(2, 'Huerto Sur', 'Zona Sur', 'Huerto comunitario'),
(3, 'Huerto Norte', 'Zona Norte', 'Prueba desde Thunder Client'),
(4, 'Huerto Norte', 'Zona Norte', 'Prueba desde Thunder Client'),
(7, 'HUERTO DEMO', 'ZONA ESTE', 'huerto de cosechas....');

-- --------------------------------------------------------

--
-- Table structure for table `parcelas`
--

CREATE TABLE `parcelas` (
  `id` int(11) NOT NULL,
  `huerto_id` int(11) NOT NULL,
  `codigo` varchar(20) NOT NULL,
  `area_m2` decimal(8,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `parcelas`
--

INSERT INTO `parcelas` (`id`, `huerto_id`, `codigo`, `area_m2`) VALUES
(1, 1, 'P-01', 12.50),
(2, 1, 'P-02', 10.00),
(3, 2, 'P-01', 15.00),
(4, 1, 'P-03', 8.50),
(7, 7, 'D-01', 10.00);

-- --------------------------------------------------------

--
-- Table structure for table `siembras`
--

CREATE TABLE `siembras` (
  `id` int(11) NOT NULL,
  `parcela_id` int(11) NOT NULL,
  `cultivo_id` int(11) NOT NULL,
  `usuario_id` int(11) DEFAULT NULL,
  `fecha_siembra` date NOT NULL,
  `cantidad` decimal(10,2) NOT NULL,
  `unidad` varchar(20) NOT NULL DEFAULT 'plantas',
  `estado` enum('sembrado','en_crecimiento','cosechado') NOT NULL DEFAULT 'sembrado'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `siembras`
--

INSERT INTO `siembras` (`id`, `parcela_id`, `cultivo_id`, `usuario_id`, `fecha_siembra`, `cantidad`, `unidad`, `estado`) VALUES
(1, 1, 1, NULL, '2026-09-01', 30.00, 'plantas', 'cosechado'),
(2, 2, 2, NULL, '2026-10-15', 20.00, 'plantas', 'en_crecimiento'),
(3, 3, 3, NULL, '2026-12-01', 50.00, 'gramos', 'en_crecimiento'),
(5, 1, 2, 1, '2026-12-08', 25.00, 'plantas', 'cosechado'),
(6, 1, 1, 1, '2026-12-01', 15.00, 'plantas', 'sembrado'),
(7, 3, 3, 1, '2026-12-08', 34.00, 'semillas', 'cosechado'),
(8, 7, 6, 1, '2026-12-08', 20.00, 'plantas', 'cosechado');

-- --------------------------------------------------------

--
-- Table structure for table `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `email` varchar(120) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('admin','agricultor') NOT NULL DEFAULT 'agricultor',
  `creado_en` timestamp NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `usuarios`
--

INSERT INTO `usuarios` (`id`, `nombre`, `email`, `password_hash`, `rol`, `creado_en`) VALUES
(1, 'Administrador', 'admin@huertos.com', 'scrypt:32768:8:1$DCNIgfQpXU7YMmui$9f0207b9e2d782d194a6e1b7595a5d8bfba9c32f4a8f164d6f084888e4e445152a5253c80fa45d6501f6cec2bac96f073aa05abc6c45fa27bf50900b22e46d12', 'admin', '2026-12-09 00:43:55');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cosechas`
--
ALTER TABLE `cosechas`
  ADD PRIMARY KEY (`id`),
  ADD KEY `siembra_id` (`siembra_id`);

--
-- Indexes for table `cultivos`
--
ALTER TABLE `cultivos`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indexes for table `huertos`
--
ALTER TABLE `huertos`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `parcelas`
--
ALTER TABLE `parcelas`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `huerto_id` (`huerto_id`,`codigo`);

--
-- Indexes for table `siembras`
--
ALTER TABLE `siembras`
  ADD PRIMARY KEY (`id`),
  ADD KEY `parcela_id` (`parcela_id`),
  ADD KEY `cultivo_id` (`cultivo_id`),
  ADD KEY `usuario_id` (`usuario_id`);

--
-- Indexes for table `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cosechas`
--
ALTER TABLE `cosechas`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `cultivos`
--
ALTER TABLE `cultivos`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `huertos`
--
ALTER TABLE `huertos`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `parcelas`
--
ALTER TABLE `parcelas`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `siembras`
--
ALTER TABLE `siembras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `cosechas`
--
ALTER TABLE `cosechas`
  ADD CONSTRAINT `cosechas_ibfk_1` FOREIGN KEY (`siembra_id`) REFERENCES `siembras` (`id`);

--
-- Constraints for table `parcelas`
--
ALTER TABLE `parcelas`
  ADD CONSTRAINT `parcelas_ibfk_1` FOREIGN KEY (`huerto_id`) REFERENCES `huertos` (`id`);

--
-- Constraints for table `siembras`
--
ALTER TABLE `siembras`
  ADD CONSTRAINT `siembras_ibfk_1` FOREIGN KEY (`parcela_id`) REFERENCES `parcelas` (`id`),
  ADD CONSTRAINT `siembras_ibfk_2` FOREIGN KEY (`cultivo_id`) REFERENCES `cultivos` (`id`),
  ADD CONSTRAINT `siembras_ibfk_3` FOREIGN KEY (`usuario_id`) REFERENCES `usuarios` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
