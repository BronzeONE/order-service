-- 2.2. Количество дочерних элементов первого уровня вложенности для категорий
SELECT
    cat.name AS "Категория",
    COUNT(sub.id) AS "Количество непосредственных потомков"
FROM categories cat
LEFT JOIN categories sub ON sub.parent_id = cat.id
GROUP BY cat.id, cat.name
ORDER BY cat.name;