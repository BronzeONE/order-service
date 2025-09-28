-- 2.3.1. Топ-5 самых покупаемых товаров за последний месяц (VIEW)
CREATE OR REPLACE VIEW top_5_products_last_month AS
SELECT
    p.name AS "Наименование товара",
    -- Получаем корневую категорию товара с помощью рекурсивного CTE
    (WITH RECURSIVE category_path AS (
        SELECT id, name, parent_id
        FROM categories
        WHERE id = p.category_id
        UNION ALL
        SELECT c.id, c.name, c.parent_id
        FROM categories c
        INNER JOIN category_path cp ON c.id = cp.parent_id
    )
    SELECT name FROM category_path WHERE parent_id IS NULL LIMIT 1
    ) AS "Категория 1-го уровня",
    SUM(oi.quantity) AS "Общее количество проданных штук"
FROM order_items oi
INNER JOIN orders o ON oi.order_id = o.id
INNER JOIN products p ON oi.product_id = p.id
WHERE o.order_date >= DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')
  AND o.order_date < DATE_TRUNC('month', CURRENT_DATE)
GROUP BY p.id, p.name, p.category_id
ORDER BY "Общее количество проданных штук" DESC
LIMIT 5;

-- Для использования View:
-- SELECT * FROM top_5_products_last_month;