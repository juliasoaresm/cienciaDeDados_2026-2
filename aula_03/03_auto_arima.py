import pandas as pd
import plotly.express as px
from statsforecast.models import AutoARIMA

df = pd.read_csv ("../data/coffes_sales.csv")
df ['data'] = pd.to_datetime(df['data'])
df = df.sort_values("data")
print(df.head())

days = 7
training = df.iloc[:-days]
test = df.iloc[-days:].copy()
print("Dias do treino: ", len(training))
print ("Dias do teste: ", len(test))

model = AutoARIMA(season_length=days)
model.fit(training["vendas"])

prediction = model.predict(h=days)
test["prediction"] = prediction["mean"]
print(test.round(1))

fig = px.line(
    test, x="data",
    y=["vendas", "prediction"],
    markers=True,
    title="Ultimos 7 dias: Vendas reais",
    labels={"data": "Data", "value": "Unidades vendidas", "variable": "Série"},
)

fig.show()

model.fit(df["vendas"])
futuro = pd.DataFrame({
    "data": pd.date_range(df["data"].max() + pd.Timedelta(days=1), periods=7),
    "previsao": model.predict(h=7)["mean"],
})
print(futuro.round(1))

fig_final = px.line(
    df, x="data", y="vendas",
    title="Vendas da cafeteria e previsão dos próximos 7 dias",
    labels={"data": "Data", "vendas": "Unidades vendidas"},
)
fig_final.update_traces(name="Vendas reais", showlegend=True, line_color="royalblue")
fig_final.add_scatter(
    x=futuro["data"], y=futuro["previsao"],
    mode="lines+markers", name="Previsão Auto ARIMA",
    line=dict(color="darkorange"),
)