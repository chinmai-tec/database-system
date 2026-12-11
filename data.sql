INSERT INTO Teams (TEAM_NAME, GAME, COUNTRY) VALUES
    ('Sentinels',   'Valorant',          'USA'),
    ('FaZe Clan',   'CS2',               'USA'),
    ('T1',          'League of Legends', 'South Korea'),
    ('Team Liquid', 'Valorant',          'Netherlands');

INSERT INTO Players (GAMERTAG, REALNAME, AGE, ROLE, TEAM_ID) VALUES
    ('TenZ',      'Tyson Ngo',         23, 'Duelist',       1),
    ('Zekken',    'Zachary Patrone',   19, 'Entry Fragger', 1),
    ('Sacy',      'Gustavo Rossi',     28, 'Support',       1),
    ('JohnQT',    'Mohammed Ouarid',   24, 'IGL',           1),
    ('Rain',      'Håvard Nygaard',    29, 'Rifler',        2),
    ('Broky',     'Helvijs Saukants',  23, 'AWPer',         2),
    ('Frozen',    'David Čerňanský',   22, 'Rifler',        2),
    ('Karrigan',  'Finn Andersen',     34, 'IGL',           2),
    ('Faker',     'Lee Sang-hyeok',    28, 'Mid Laner',     3),
    ('Zeus',      'Choi Woo-je',       20, 'Top Laner',     3),
    ('Gumayusi',  'Lee Min-hyeong',    22, 'ADC',           3),
    ('Keria',     'Ryu Min-seok',      22, 'Support',       3),
    ('nAts',      'Ayaz Akhmetshin',   22, 'Sentinel',      4),
    ('Jamppi',    'Elias Olkkonen',    23, 'Flex',          4),
    ('Soulcas',   'Dom Sulcas',        24, 'Support',       4),
    ('Redgar',    'Igor Vlasov',       27, 'IGL',           4);

INSERT INTO Tournaments (TOURNAMENT_NAME, GAME, PRIZE_POOL, WINNER_TEAM, LOCATION) VALUES
    ('Valorant Champions', 'Valorant',          '$1,000,000', 'Sentinels', 'Los Angeles'),
    ('IEM Cologne',        'CS2',               '$500,000',   'FaZe Clan', 'Germany'),
    ('World Championship', 'League of Legends', '$2,000,000', 'T1',        'Seoul');
