USE SaudeDF;
GO

BULK INSERT dbo.Atendimentos
FROM 'C:\Users\josie\Downloads\julho_agosto_setembro.csv'
WITH
(
    FIRSTROW = 2,
    FIELDTERMINATOR = ';',
    ROWTERMINATOR = '\n',
    CODEPAGE = '65001',
    TABLOCK
);
GO