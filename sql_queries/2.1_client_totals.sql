-- 2.1. Получение информации о сумме товаров заказанных под каждого клиента
SELECT
    c.name AS "Наименование клиента",
    COALESCE(SUM(oi.quantity * p.price), 0) AS "Сумма"
FROM clients c
LEFT JOIN orders o ON o.client_id = c.id
LEFT JOIN order_items oi ON oi.order_id = o.id
LEFT JOIN products p ON oi.product_id = p.id
GROUP BY c.id, c.name
ORDER BY "Сумма" DESC;