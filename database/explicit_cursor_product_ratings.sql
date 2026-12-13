
SET SERVEROUTPUT ON;

DECLARE
    CURSOR product_cursor IS
        SELECT
            pv.product_id,
            ROUND(AVG(r.rating), 2) AS average_rating,
            COUNT(r.review_id) AS total_reviews
        FROM PRODUCT_VARIANT pv
        JOIN REVIEW r
            ON r.variant_id = pv.variant_id
        WHERE r.rating IS NOT NULL
        GROUP BY pv.product_id
        ORDER BY average_rating DESC;

    v_product_id PRODUCT.product_id%TYPE;
    v_average NUMBER;
    v_total_reviews NUMBER;

BEGIN
    OPEN product_cursor;

    LOOP
        FETCH product_cursor
        INTO v_product_id, v_average, v_total_reviews;

        EXIT WHEN product_cursor%NOTFOUND;

        DBMS_OUTPUT.PUT_LINE(
            'Product: ' || v_product_id ||
            ' | Average: ' || v_average ||
            ' | Reviews: ' || v_total_reviews
        );
    END LOOP;

    CLOSE product_cursor;
END;
/

SET SERVEROUTPUT ON;

DECLARE
    CURSOR product_reviews(p_product_id VARCHAR2) IS
        SELECT
            r.review_id,
            r.fit,
            r.rating,
            r.review_summary
        FROM REVIEW r
        JOIN PRODUCT_VARIANT pv
            ON pv.variant_id = r.variant_id
        WHERE pv.product_id = p_product_id;

BEGIN
    FOR review_record IN product_reviews('1000254')
    LOOP
        DBMS_OUTPUT.PUT_LINE(
            'Review ID: ' || review_record.review_id ||
            ' | Fit: ' || review_record.fit ||
            ' | Rating: ' || NVL(TO_CHAR(review_record.rating), 'No rating')
        );
    END LOOP;
END;
/
