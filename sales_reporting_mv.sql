-- Adapt table and column names to your schema before execution.
-- The example assumes SALES(SALE_ID, SALE_DATE, CUSTOMER_ID, AMOUNT).

CREATE MATERIALIZED VIEW sales_reporting_mv
BUILD IMMEDIATE
REFRESH COMPLETE ON DEMAND
AS
SELECT
    TRUNC(sale_date, 'MM') AS sales_month,
    COUNT(*) AS transaction_count,
    COUNT(DISTINCT customer_id) AS customer_count,
    SUM(amount) AS total_sales
FROM sales
GROUP BY TRUNC(sale_date, 'MM');

-- Example scheduled refresh: every day at 02:00.
BEGIN
  DBMS_SCHEDULER.CREATE_JOB(
    job_name        => 'REFRESH_SALES_REPORTING_MV',
    job_type        => 'PLSQL_BLOCK',
    job_action      => 'BEGIN DBMS_MVIEW.REFRESH(''SALES_REPORTING_MV'', ''C''); END;',
    start_date      => SYSTIMESTAMP,
    repeat_interval => 'FREQ=DAILY;BYHOUR=2;BYMINUTE=0;BYSECOND=0',
    enabled         => TRUE,
    comments        => 'Daily refresh of sales reporting materialized view'
  );
END;
/

-- Monitor refresh metadata and job status using DBA/ALL views as permitted:
-- SELECT MVIEW_NAME, LAST_REFRESH_DATE, STALENESS
-- FROM USER_MVIEWS WHERE MVIEW_NAME = 'SALES_REPORTING_MV';
-- SELECT JOB_NAME, STATE, LAST_START_DATE, LAST_RUN_DURATION
-- FROM USER_SCHEDULER_JOBS WHERE JOB_NAME = 'REFRESH_SALES_REPORTING_MV';
