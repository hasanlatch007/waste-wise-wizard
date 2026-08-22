import psycopg2
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA


def predict_data():
    conn = psycopg2.connect(database="integration", user='team', password='integration', host='localhost',
                            port='5432')
    cursor = conn.cursor()

    cursor.execute('''SELECT type FROM actions WHERE date = CURRENT_DATE;''')
    results = cursor.fetchall()

    type = []
    for row in results:
        for field in row:
            type.append(field)

    average = 0
    cursor.execute(
        '''SELECT AVG(subquery.count_per_date) FROM( SELECT COUNT(date) AS count_per_date FROM ACTIONS GROUP BY date ) as subquery;''')
    results = cursor.fetchall()
    for row in results:
        for field in row:
            average = field

    # Test variables MAX is 50
    amount_other = 50
    amount_plastic = 48

    # If other or plastic is 0 (AKA full) we assume they have changed it so we go back to 50
    # Then per calculation we check how much trash they've put in.
    for ty in type:
        if amount_other == 0:
            amount_other = 50
        if amount_plastic == 0:
            amount_plastic = 50

        if ty == 'Plastic':
            amount_plastic = amount_plastic - 1;
        if ty == 'Other':
            amount_other = amount_other - 1;

    cursor.execute('''SELECT count(type),date FROM actions WHERE type = 'Other' GROUP BY date''')

    d = pd.DataFrame(cursor.fetchall(), columns=['Amount', 'Date'])

    # Other PREDICTIONS
    d['Date'] = pd.to_datetime(d['Date'])
    d.set_index('Date', inplace=True)

    model = ARIMA(d['Amount'], order=(len(d) - 1, (len(d) / 2), len(d) - 1))
    fit_model = model.fit()
    forecast = fit_model.forecast(steps=7)

    data = "PL"
    for predict in forecast:
        data = data + " " + str(round(predict, 3))

    cursor.execute('''SELECT count(type),date FROM actions WHERE type = 'Plastic' GROUP BY date''')

    d = pd.DataFrame(cursor.fetchall(), columns=['Amount', 'Date'])

    # PLASTIC PREDICTIONS
    d['Date'] = pd.to_datetime(d['Date'])
    d.set_index('Date', inplace=True)

    model = ARIMA(d['Amount'], order=(len(d) - 1, (len(d) / 2), len(d) - 1))
    fit_model = model.fit()
    forecast = fit_model.forecast(steps=7)

    data = data + " OT"
    for predict in forecast:
        data = data + " " + str(round(predict, 3))

    print(data)
    print(amount_other)
    print(amount_plastic)
    print(average)

    sql = "INSERT INTO calculations (nr,date,predicted,amount_plastic_fit,amount_others_fit,average) VALUES (nextval('seq_calculations'),CURRENT_DATE,%s,%s,%s,%s)"
    val = (data, amount_plastic, amount_other, average)

    cursor.execute(sql, val)

    conn.commit()
