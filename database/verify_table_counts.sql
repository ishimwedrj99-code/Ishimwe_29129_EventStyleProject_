SELECT 'CUSTOMER' AS table_name, COUNT(*) AS total FROM CUSTOMER
UNION ALL
SELECT 'CUSTOMER_MEASUREMENT', COUNT(*) FROM CUSTOMER_MEASUREMENT
UNION ALL
SELECT 'PRODUCT', COUNT(*) FROM PRODUCT
UNION ALL
SELECT 'CATEGORY', COUNT(*) FROM CATEGORY
UNION ALL
SELECT 'PRODUCT_CATEGORY', COUNT(*) FROM PRODUCT_CATEGORY
UNION ALL
SELECT 'PRODUCT_VARIANT', COUNT(*) FROM PRODUCT_VARIANT
UNION ALL
SELECT 'OCCASION', COUNT(*) FROM OCCASION
UNION ALL
SELECT 'REVIEW', COUNT(*) FROM REVIEW
UNION ALL
SELECT 'REVIEW_AUDIT', COUNT(*) FROM REVIEW_AUDIT;
-- Check reviews without a valid customer measurement
SELECT COUNT(*) AS invalid_measurements
FROM REVIEW r
LEFT JOIN CUSTOMER_MEASUREMENT m
    ON r.measurement_id = m.measurement_id
WHERE m.measurement_id IS NULL;

-- Check reviews without a valid product variant
SELECT COUNT(*) AS invalid_variants
FROM REVIEW r
LEFT JOIN PRODUCT_VARIANT v
    ON r.variant_id = v.variant_id
WHERE v.variant_id IS NULL;

-- Check invalid product-category relationships
SELECT COUNT(*) AS invalid_categories
FROM REVIEW r
JOIN PRODUCT_VARIANT v
    ON r.variant_id = v.variant_id
LEFT JOIN PRODUCT_CATEGORY pc
    ON pc.product_id = v.product_id
   AND pc.category_id = r.category_id
WHERE pc.product_id IS NULL;
SELECT object_type, object_name, status
FROM USER_OBJECTS
WHERE object_type IN (
    'PROCEDURE',
    'FUNCTION',
    'PACKAGE',
    'PACKAGE BODY',
    'TRIGGER'
)
ORDER BY object_type, object_name;
SELECT trigger_name, status
FROM USER_TRIGGERS
ORDER BY trigger_name;