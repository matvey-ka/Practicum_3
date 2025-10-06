rubles, kopecks, amount_of_sales = map(int, input().split())
profit = (rubles * 100 + kopecks) * amount_of_sales
profit_rubles = profit // 100
profit_kopecks = profit % 100
print(f'{profit_rubles} руб. {profit_kopecks} коп.')