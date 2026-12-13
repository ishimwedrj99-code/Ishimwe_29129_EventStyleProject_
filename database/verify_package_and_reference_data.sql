
SELECT argument_name, position, data_type, in_out
FROM user_arguments
WHERE package_name = 'PKG_EVENTSTYLE'
  AND object_name = 'REGISTER_REVIEW'
ORDER BY sequence;
SELECT occasion_id, occasion_name
FROM occasion
ORDER BY occasion_id;
SELECT category_id, category_name
FROM category
ORDER BY category_name;
SELECT
    pv.variant_id,
    pv.product_id,
    pv.size_code,
    c.category_id,
    c.category_name
FROM product_variant pv
JOIN product_category pc
    ON pv.product_id = pc.product_id
JOIN category c
    ON pc.category_id = c.category_id
FETCH FIRST 10 ROWS ONLY;
SELECT customer_id
FROM customer
FETCH FIRST 5 ROWS ONLY;
SELECT constraint_name, search_condition
FROM user_constraints
WHERE table_name = 'REVIEW'
  AND constraint_type = 'C';
  SELECT line, text
FROM user_source
WHERE name = 'PKG_EVENTSTYLE'
  AND type = 'PACKAGE BODY'
ORDER BY line;
SELECT COUNT(DISTINCT c.customer_id) AS customers_with_measurements
FROM customer c
JOIN customer_measurement cm
    ON c.customer_id = cm.customer_id;
    SELECT COUNT(*) AS customers_without_measurements
FROM customer c
WHERE NOT EXISTS (
    SELECT 1
    FROM customer_measurement cm
    WHERE cm.customer_id = c.customer_id
);
SELECT *
FROM review
ORDER BY review_id DESC
FETCH FIRST 1 ROW ONLY;
SELECT *
FROM review_audit
ORDER BY audit_id DESC
FETCH FIRST 5 ROWS ONLY;
SELECT table_name, column_name, data_type
FROM user_tab_columns
WHERE table_name IN ('CUSTOMER', 'PRODUCT', 'REVIEW')
ORDER BY table_name, column_id;