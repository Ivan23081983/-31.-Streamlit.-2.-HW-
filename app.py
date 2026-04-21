import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Функция для загрузки CSV
@st.cache_data
def load_data(file):
    try:
        data = pd.read_csv(file)
        return data
    except Exception as e:
        st.error(f"Ошибка загрузки файла: {e}")

# Основная логика приложения
def main():
    st.title("Анализ CSV-файла")

    # Загрузка файла
    uploaded_file = st.file_uploader("Загрузите CSV-файл", type=['csv'])
    if uploaded_file is not None:
        data = load_data(uploaded_file)

        # Отображение первых 10 строк данных
        st.dataframe(data.head(10))

        # Выбор столбцов для анализа
        numeric_columns = data.select_dtypes(include=['float64', 'int64']).columns.tolist()
        if numeric_columns:
            selected_column = st.selectbox("Выберите числовой столбец для статистики:", numeric_columns)

            if selected_column:
                st.write("Статистический анализ:")
                st.write(f"Среднее: {data[selected_column].mean():.2f}")
                st.write(f"Медиана: {data[selected_column].median():.2f}")
                st.write(f"Стандартное отклонение: {data[selected_column].std():.2f}")

        # Выбор пар столбцов для графиков
        scatter_columns = data.select_dtypes(include=['float64', 'int64']).columns.tolist()
        x_column = st.selectbox("Выберите X-ось:", scatter_columns)
        y_column = st.selectbox("Выберите Y-ось:", scatter_columns)

        if x_column and y_column:
            chart_type = st.selectbox("Выберите тип графика:", ["Линейный", "Точечный"])
            if chart_type == "Линейный":
                st.line_chart(data[[x_column, y_column]])
            else:
                st.scatter_chart(data[[x_column, y_column]])

        # Распределение выбранного столбца
        if selected_column:
            st.write("График распределения:")
            sns.histplot(data[selected_column], kde=True)
            plt.xlabel(selected_column)
            plt.title('График распределения')
            st.pyplot()

            # График взаимного распределения
            if x_column and y_column:
                st.write("График взаимного распределения:")
                fig = px.scatter(data, x=x_column, y=y_column, title="Взаимное распределение")
                st.plotly_chart(fig)

if __name__ == "__main__":
    main()