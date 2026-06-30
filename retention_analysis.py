import pandas as pd

data = pd.read_csv('https://code.s3.yandex.net/datasets/PA_5_6_2_exp_period_events.csv')
data['time'] = pd.to_datetime(data['time'])

# 1. Уникальные пользователи первой недели (15–21 июля)
first_week_unique = data[
    (data['time'] >= '2024-07-15') &
    (data['time'] < '2024-07-22')
][['user_id', 'group_name']].drop_duplicates()

# 2. Уникальные пользователи второй недели (22–28 июля), которые были в первой неделе
second_week_unique = data[
    (data['time'] >= '2024-07-22') &
    (data['time'] < '2024-07-29') &
    (data['user_id'].isin(first_week_unique['user_id']))
][['user_id', 'group_name']].drop_duplicates()

# 3. Подсчёт по группам
week1_counts = first_week_unique.groupby('group_name')['user_id'].nunique()
week2_counts = second_week_unique.groupby('group_name')['user_id'].nunique()

# 4. Расчёт Retention Rate
retention = pd.DataFrame({
    'Группа': week1_counts.index,
    'cnt_users_week_1': week1_counts.values,
    'cnt_users_week_2': week2_counts.reindex(week1_counts.index, fill_value=0).values,
})
retention['RR WoW'] = retention['cnt_users_week_2'] / retention['cnt_users_week_1']

print(retention.head())
