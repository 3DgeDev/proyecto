USE Lonja;
GO
DELETE FROM pagos_compradores;
DELETE FROM pagos_barcos;
DELETE FROM facturas_lotes;
DELETE FROM facturas;
DELETE FROM pujas;
DELETE FROM lotes;
DELETE FROM faenas;
DELETE FROM compradores_credito;
DELETE FROM compradores;
DELETE FROM caladeros;
DELETE FROM barcos;
DELETE FROM especies;
DELETE FROM auditoria_facturas;
DELETE FROM auditoria_lotes;
DELETE FROM auditoria_pujas;
GO
DBCC CHECKIDENT('especies', RESEED, 0);
DBCC CHECKIDENT('barcos', RESEED, 0);
DBCC CHECKIDENT('caladeros', RESEED, 0);
DBCC CHECKIDENT('compradores', RESEED, 0);
DBCC CHECKIDENT('compradores_credito', RESEED, 0);
DBCC CHECKIDENT('faenas', RESEED, 0);
DBCC CHECKIDENT('lotes', RESEED, 0);
DBCC CHECKIDENT('pujas', RESEED, 0);
DBCC CHECKIDENT('facturas', RESEED, 0);
DBCC CHECKIDENT('facturas_lotes', RESEED, 0);
DBCC CHECKIDENT('pagos_barcos', RESEED, 0);
DBCC CHECKIDENT('pagos_compradores', RESEED, 0);
DBCC CHECKIDENT('auditoria_facturas', RESEED, 0);
DBCC CHECKIDENT('auditoria_lotes', RESEED, 0);
DBCC CHECKIDENT('auditoria_pujas', RESEED, 0);
GO
