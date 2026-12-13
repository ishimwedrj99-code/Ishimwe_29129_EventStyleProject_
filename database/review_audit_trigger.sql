CREATE TABLE REVIEW_AUDIT (
    audit_id NUMBER GENERATED ALWAYS AS IDENTITY,
    review_id NUMBER,
    action_type VARCHAR2(20),
    action_date TIMESTAMP DEFAULT SYSTIMESTAMP,
    action_user VARCHAR2(100),
    old_rating NUMBER,
    new_rating NUMBER,
    CONSTRAINT pk_review_audit PRIMARY KEY (audit_id)
);

CREATE OR REPLACE TRIGGER trg_review_audit
AFTER INSERT OR UPDATE OR DELETE
ON REVIEW
FOR EACH ROW
BEGIN

    IF INSERTING THEN
        INSERT INTO REVIEW_AUDIT (
            review_id,
            action_type,
            action_date,
            action_user,
            old_rating,
            new_rating
        )
        VALUES (
            :NEW.review_id,
            'INSERT',
            SYSTIMESTAMP,
            USER,
            NULL,
            :NEW.rating
        );

    ELSIF UPDATING THEN
        INSERT INTO REVIEW_AUDIT (
            review_id,
            action_type,
            action_date,
            action_user,
            old_rating,
            new_rating
        )
        VALUES (
            :OLD.review_id,
            'UPDATE',
            SYSTIMESTAMP,
            USER,
            :OLD.rating,
            :NEW.rating
        );

    ELSIF DELETING THEN
        INSERT INTO REVIEW_AUDIT (
            review_id,
            action_type,
            action_date,
            action_user,
            old_rating,
            new_rating
        )
        VALUES (
            :OLD.review_id,
            'DELETE',
            SYSTIMESTAMP,
            USER,
            :OLD.rating,
            NULL
        );
    END IF;

END;
/
SELECT COLUMN_NAME, DATA_TYPE
FROM USER_TAB_COLUMNS
WHERE TABLE_NAME = 'REVIEW_AUDIT'
ORDER BY COLUMN_ID;
SELECT TRIGGER_NAME, STATUS
FROM USER_TRIGGERS
WHERE TRIGGER_NAME = 'TRG_REVIEW_AUDIT';
SELECT LINE, POSITION, TEXT
FROM USER_ERRORS
WHERE NAME = 'TRG_REVIEW_AUDIT'
AND TYPE = 'TRIGGER';
SELECT review_id, rating
FROM REVIEW
WHERE rating IS NOT NULL
FETCH FIRST 1 ROW ONLY;
UPDATE REVIEW
SET rating = 8
WHERE review_id = 42;

COMMIT;
SELECT
    audit_id,
    review_id,
    action_type,
    action_date,
    action_user,
    old_rating,
    new_rating
FROM REVIEW_AUDIT
ORDER BY audit_id DESC
FETCH FIRST 5 ROWS ONLY;
SELECT object_type, object_name, status
FROM USER_OBJECTS
WHERE status <> 'VALID'
ORDER BY object_type, object_name;