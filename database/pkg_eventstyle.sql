
CREATE OR REPLACE PACKAGE pkg_eventstyle AS

    PROCEDURE register_review (
        p_customer_id    IN VARCHAR2,
        p_variant_id     IN NUMBER,
        p_category_id    IN NUMBER,
        p_occasion_id    IN NUMBER,
        p_fit            IN VARCHAR2,
        p_rating         IN NUMBER,
        p_review_summary IN VARCHAR2,
        p_review_text    IN VARCHAR2
    );

    FUNCTION average_rating (
        p_product_id IN VARCHAR2
    ) RETURN NUMBER;

END pkg_eventstyle;
/

CREATE OR REPLACE PACKAGE BODY pkg_eventstyle AS

    PROCEDURE register_review (
        p_customer_id    IN VARCHAR2,
        p_variant_id     IN NUMBER,
        p_category_id    IN NUMBER,
        p_occasion_id    IN NUMBER,
        p_fit            IN VARCHAR2,
        p_rating         IN NUMBER,
        p_review_summary IN VARCHAR2,
        p_review_text    IN VARCHAR2
    )
    AS
        v_measurement_id NUMBER;
    BEGIN
        SELECT measurement_id
        INTO v_measurement_id
        FROM (
            SELECT measurement_id
            FROM CUSTOMER_MEASUREMENT
            WHERE customer_id = p_customer_id
            ORDER BY measurement_id DESC
        )
        WHERE ROWNUM = 1;

        INSERT INTO REVIEW (
            measurement_id, variant_id, category_id,
            occasion_id, fit, rating, review_date,
            review_summary, review_text
        )
        VALUES (
            v_measurement_id, p_variant_id, p_category_id,
            p_occasion_id, p_fit, p_rating, SYSDATE,
            p_review_summary, p_review_text
        );
    END register_review;

    FUNCTION average_rating (
        p_product_id IN VARCHAR2
    ) RETURN NUMBER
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
    END average_rating;

END pkg_eventstyle;
/
SELECT OBJECT_NAME, OBJECT_TYPE, STATUS
FROM USER_OBJECTS
WHERE OBJECT_NAME = 'PKG_EVENTSTYLE';
SELECT pkg_eventstyle.average_rating('2260466') AS average_rating
FROM DUAL;
SET SERVEROUTPUT ON;

BEGIN
    pkg_eventstyle.register_review(
        p_customer_id    => '588848',
        p_variant_id     => 1493,
        p_category_id    => 4,
        p_occasion_id    => 1,
        p_fit            => 'fit',
        p_rating         => 8,
        p_review_summary => 'Package procedure test',
        p_review_text    => 'Testing the EventStyle package.'
    );

    COMMIT;

    DBMS_OUTPUT.PUT_LINE('Package procedure executed successfully.');
END;
/
SELECT COUNT(*)
FROM REVIEW
WHERE review_summary = 'Package procedure test';