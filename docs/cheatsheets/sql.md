# SQL rápido

```sql
SELECT ip, COUNT(*) FROM logins GROUP BY ip HAVING COUNT(*)>3;
```
