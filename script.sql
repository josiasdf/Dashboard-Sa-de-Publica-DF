/* ==========================================================
   Projeto: Dashboard Saúde Pública DF
   Banco de Dados: SaudeDF
   Autor: Equipe 04
   Objetivo: Criar o banco e a tabela utilizada no Dashboard
   ========================================================== */

-- Cria o banco caso ele não exista
IF DB_ID('SaudeDF') IS NULL
BEGIN
    CREATE DATABASE SaudeDF;
END
GO

USE SaudeDF;
GO

-- Remove a tabela caso já exista
IF OBJECT_ID('dbo.Atendimentos', 'U') IS NOT NULL
BEGIN
    DROP TABLE dbo.Atendimentos;
END
GO

-- Criação da tabela
CREATE TABLE dbo.Atendimentos
(
    id INT IDENTITY(1,1) PRIMARY KEY,

    i_ano_compt INT,

    i_mes_compt INT,

    i_desc_car_int_atend NVARCHAR(200),

    i_desc_complex_proc NVARCHAR(200),

    i_desc_estab_cnes NVARCHAR(300),

    i_desc_proc_realizado NVARCHAR(500),

    i_qtd INT
);
GO

PRINT 'Banco e tabela criados com sucesso!';
GO