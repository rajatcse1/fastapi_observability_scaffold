CREATE SCHEMA IF NOT EXISTS `PROJECT_ID.observability`;

CREATE TABLE IF NOT EXISTS `PROJECT_ID.observability.application_logs`
(
  id STRING NOT NULL,
  timestamp TIMESTAMP NOT NULL,
  level STRING NOT NULL,
  message STRING NOT NULL,
  source STRING NOT NULL,
  actor_user_id STRING NOT NULL,
  request_id STRING NOT NULL,
  metadata_json JSON
)
PARTITION BY DATE(timestamp)
CLUSTER BY level, source, actor_user_id;
