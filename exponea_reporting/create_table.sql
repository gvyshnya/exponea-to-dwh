-- creates initial table exponea_email
CREATE TABLE `ExponeaEmail` (
  `id` char(255) NOT NULL PRIMARY KEY,
  `action_name` varchar(255) NOT NULL,
  `action_id` varchar(40) NOT NULL,
  `campaign_name` varchar(255) NOT NULL,
  `campaign_id` varchar(40) NOT NULL,
  `country` varchar(2) NOT NULL,
  `project` varchar(4) NOT NULL,
  `day` datetime NOT NULL,
  `enqueued` int NOT NULL,
  `delivered` int NOT NULL,
  `complained` int NOT NULL,
  `unsubscribed` int NOT NULL,
  `bounced` int NOT NULL,
  `opened` int NOT NULL,
  `clicked` int NOT NULL,
  `attributed_bookings` int DEFAULT 0);
