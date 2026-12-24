-- Check which database contains our tables
SELECT TABLE_SCHEMA, TABLE_NAME
FROM information_schema.TABLES
WHERE TABLE_SCHEMA IN ('SocialDB', 'python_learning')
ORDER BY TABLE_SCHEMA, TABLE_NAME;