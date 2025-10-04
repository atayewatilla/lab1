import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def process_sales_data():
    data = {
        'Товар': ['Яблоки', 'Бананы', 'Апельсины', 'Груши', 'Яблоки', 'Бананы', 'Апельсины'],
        'Цена': [50, 80, np.nan, 120, 55, 85, 90],
        'Количество': [100, 150, 200, 50, -10, 2000, 180]
    }

    df = pd.DataFrame(data)
    print("Исходные данные:")
    print(df)

    df['Цена'] = df['Цена'].fillna(df['Цена'].median())
    print("\nПосле заполнения пропусков:")
    print(df)

    df = df[(df['Количество'] >= 1) & (df['Количество'] <= 1000)]
    print("\nПосле удаления выбросов:")
    print(df)

    df['Общая_стоимость'] = df['Цена'] * df['Количество']
    print("\nС добавлением общей стоимости:")
    print(df)

    revenue_by_product = df.groupby('Товар')['Общая_стоимость'].sum()
    print("\nВыручка по товарам:")
    print(revenue_by_product)

    plt.figure(figsize=(10, 6))
    revenue_by_product.plot(kind='bar', color=['skyblue', 'lightgreen', 'lightcoral', 'gold'])
    plt.title('Выручка по товарам')
    plt.xlabel('Товар')
    plt.ylabel('Выручка')
    plt.xticks(rotation=45)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.show()


process_sales_data()