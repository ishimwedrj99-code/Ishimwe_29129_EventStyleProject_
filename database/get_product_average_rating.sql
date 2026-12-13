
CREATE OR REPLACE FUNCTION get_product_average_rating (
    p_product_id IN VARCHAR2
)
RETURN NUMBER
AS
    v_average NUMBER;
BEGIN
    SELECT AVG(r.rating)
    INTO v_average
    FROM REVIEW r
    JOIN PRODUCT_VARIANT pv
        ON pv.variant_id = r.variant_id
    WHERE pv.product_id = p_product_id;

    RETURN ROUND(v_average, 2);
END;
/
SELECT OBJECT_NAME, STATUS
FROM USER_OBJECTS
WHERE OBJECT_NAME = 'GET_PRODUCT_AVERAGE_RATING'
AND OBJECT_TYPE = 'FUNCTION';
SELECT product_id
FROM PRODUCT
FETCH FIRST 5 ROWS ONLY;
SELECT get_product_average_rating('1000254')
FROM DUAL;
SELECT product_id
FROM PRODUCT
FETCH FIRST 5 ROWS ONLY;
SELECT get_product_average_rating('1000254') AS average_rating
FROM DUAL;