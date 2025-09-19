-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 19-09-2025 a las 23:54:43
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `mc_empresa_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `clientes`
--

CREATE TABLE `clientes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `direccion` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `clientes`
--

INSERT INTO `clientes` (`id`, `nombre`, `email`, `telefono`, `direccion`, `created_at`) VALUES
(1, 'Ana Rodríguez', 'ana.rodriguez@empresa.com', '555-1122', 'Calle Comercial 123, Zona Industrial', '2025-09-19 21:35:03'),
(2, 'Luis Martínez', 'luis.martinez@negocio.com', '555-3344', 'Avenida Empresarial 456, Parque Industrial', '2025-09-19 21:35:03'),
(3, 'Sofia Hernández', 'sofia.hernandez@compania.com', '555-5566', 'Boulevard Corporativo 789, Distrito Financiero', '2025-09-19 21:35:03'),
(4, 'Pedro González', 'pedro.gonzalez@firma.com', '555-7788', 'Paseo Ejecutivo 101, Centro de Negocios', '2025-09-19 21:35:03'),
(5, 'Elena Torres', 'elena.torres@comercial.com', '555-9900', 'Calle Mercantil 202, Plaza Comercial', '2025-09-19 21:35:03'),
(6, 'Miguel Sánchez', 'miguel.sanchez@distribuidora.com', '555-2233', 'Avenida Distribución 303, Polígono Industrial', '2025-09-19 21:35:03'),
(7, 'Laura Ramírez', 'laura.ramirez@importadora.com', '555-4455', 'Boulevard Importación 404, Puerto Libre', '2025-09-19 21:35:03'),
(8, 'Jorge Díaz', 'jorge.diaz@exportadora.com', '555-6677', 'Paseo Exportación 505, Zona Franca', '2025-09-19 21:35:03'),
(9, 'Carmen Flores', 'carmen.flores@mayorista.com', '555-8899', 'Calle Mayorista 606, Mercado Central', '2025-09-19 21:35:03'),
(10, 'Ricardo Vargas', 'ricardo.vargas@minorista.com', '555-0011', 'Avenida Minorista 707, Centro Comercial', '2025-09-19 21:35:03');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `inventario`
--

CREATE TABLE `inventario` (
  `id` int(11) NOT NULL,
  `producto_id` int(11) DEFAULT NULL,
  `cantidad` int(11) NOT NULL,
  `movimiento` enum('entrada','salida') NOT NULL,
  `fecha` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `inventario`
--

INSERT INTO `inventario` (`id`, `producto_id`, `cantidad`, `movimiento`, `fecha`) VALUES
(1, 1, 10, 'entrada', '2025-09-19 21:35:23'),
(2, 1, 5, 'entrada', '2025-09-19 21:35:23'),
(3, 2, 30, 'entrada', '2025-09-19 21:35:23'),
(4, 2, 20, 'entrada', '2025-09-19 21:35:23'),
(5, 3, 15, 'entrada', '2025-09-19 21:35:23'),
(6, 3, 5, 'entrada', '2025-09-19 21:35:23'),
(7, 4, 8, 'entrada', '2025-09-19 21:35:23'),
(8, 4, 2, 'entrada', '2025-09-19 21:35:23'),
(9, 5, 6, 'entrada', '2025-09-19 21:35:23'),
(10, 5, 2, 'entrada', '2025-09-19 21:35:23'),
(11, 6, 20, 'entrada', '2025-09-19 21:35:23'),
(12, 6, 5, 'entrada', '2025-09-19 21:35:23'),
(13, 7, 25, 'entrada', '2025-09-19 21:35:23'),
(14, 7, 5, 'entrada', '2025-09-19 21:35:23'),
(15, 8, 10, 'entrada', '2025-09-19 21:35:23'),
(16, 8, 2, 'entrada', '2025-09-19 21:35:23'),
(17, 9, 4, 'entrada', '2025-09-19 21:35:23'),
(18, 9, 2, 'entrada', '2025-09-19 21:35:23'),
(19, 10, 3, 'entrada', '2025-09-19 21:35:23'),
(20, 10, 2, 'entrada', '2025-09-19 21:35:23'),
(21, 1, 2, 'salida', '2025-09-19 21:35:23'),
(22, 2, 5, 'salida', '2025-09-19 21:35:23'),
(23, 3, 3, 'salida', '2025-09-19 21:35:23'),
(24, 4, 1, 'salida', '2025-09-19 21:35:23'),
(25, 5, 2, 'salida', '2025-09-19 21:35:23'),
(26, 6, 4, 'salida', '2025-09-19 21:35:23'),
(27, 7, 3, 'salida', '2025-09-19 21:35:23'),
(28, 8, 1, 'salida', '2025-09-19 21:35:23'),
(29, 9, 1, 'salida', '2025-09-19 21:35:23'),
(30, 10, 1, 'salida', '2025-09-19 21:35:23');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `productos`
--

CREATE TABLE `productos` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` text DEFAULT NULL,
  `precio` decimal(10,2) NOT NULL,
  `stock` int(11) NOT NULL DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `productos`
--

INSERT INTO `productos` (`id`, `nombre`, `descripcion`, `precio`, `stock`, `created_at`) VALUES
(1, 'Laptop HP Pavilion', 'Laptop HP 15.6 pulgadas, 8GB RAM, 256GB SSD, Intel Core i5', 899.99, 15, '2025-09-19 21:34:31'),
(2, 'Mouse Inalámbrico Logitech', 'Mouse óptico inalámbrico, 1600 DPI, batería de 12 meses', 25.50, 50, '2025-09-19 21:34:31'),
(3, 'Teclado Mecánico RGB', 'Teclado mecánico gaming con iluminación RGB, switches azules', 89.99, 20, '2025-09-19 21:34:31'),
(4, 'Monitor Samsung 24\"', 'Monitor LED 24 pulgadas, 1080p, 75Hz, HDMI/VGA', 199.99, 10, '2025-09-19 21:34:31'),
(5, 'Impresora Epson', 'Impresora multifuncional WiFi, tanque de tinta', 299.99, 8, '2025-09-19 21:34:31'),
(6, 'Disco Duro Externo 1TB', 'Disco duro externo USB 3.0, 1TB, compatible con PC/Mac', 79.99, 25, '2025-09-19 21:34:31'),
(7, 'Webcam HD 1080p', 'Cámara web Full HD, micrófono integrado, plug and play', 45.99, 30, '2025-09-19 21:34:31'),
(8, 'Router WiFi 6', 'Router inalámbrico WiFi 6, 3000 Mbps, 4 antenas', 129.99, 12, '2025-09-19 21:34:31'),
(9, 'Tablet Samsung Galaxy', 'Tablet 10.4 pulgadas, 64GB, Android, S Pen incluido', 349.99, 6, '2025-09-19 21:34:31'),
(10, 'Smartwatch Apple', 'Apple Watch Series 8, GPS, 45mm, resistencia al agua', 399.99, 5, '2025-09-19 21:34:31');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `username` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(200) NOT NULL,
  `nombre` varchar(100) DEFAULT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `direccion` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id`, `username`, `email`, `password`, `nombre`, `telefono`, `direccion`, `created_at`) VALUES
(6, 'admin', 'admin@mcempresa.com', 'scrypt:32768:8:1$nE55twYN55yW3m66$6f5b4833cbfb671876500c12385167efa0d5a06e1f209920ae399f84e15717a9d0a5b0fae73844fc9536475d67e43f43879cd34ac31fcb4ab5ae599441bb234e', 'admin', '0989894314', 'Tena', '2025-09-19 21:43:41');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `clientes`
--
ALTER TABLE `clientes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indices de la tabla `inventario`
--
ALTER TABLE `inventario`
  ADD PRIMARY KEY (`id`),
  ADD KEY `producto_id` (`producto_id`);

--
-- Indices de la tabla `productos`
--
ALTER TABLE `productos`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `clientes`
--
ALTER TABLE `clientes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `inventario`
--
ALTER TABLE `inventario`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT de la tabla `productos`
--
ALTER TABLE `productos`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `inventario`
--
ALTER TABLE `inventario`
  ADD CONSTRAINT `inventario_ibfk_1` FOREIGN KEY (`producto_id`) REFERENCES `productos` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
