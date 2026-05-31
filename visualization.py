import matplotlib.pyplot as plt
import seaborn as sns
import requests
import json
from datetime import datetime

# Сбор статистики запросов (имитация)
def collect_stats():
    # В реальном проекте здесь можно читать логи
    endpoints = ['/', '/api/users', '/api/data', '/health']
    stats = []
    for endpoint in endpoints:
        try:
            response = requests.get(f'http://localhost:5000{endpoint}')
            stats.append({
                'endpoint': endpoint,
                'status_code': response.status_code,
                'response_time': response.elapsed.total_seconds()
            })
        except:
            stats.append({
                'endpoint': endpoint,
                'status_code': 500,
                'response_time': 0
            })
    return stats

# Визуализация
def plot_stats(stats):
    sns.set_style("darkgrid")
    endpoints = [s['endpoint'] for s in stats]
    response_times = [s['response_time'] for s in stats]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(endpoints, response_times, color='skyblue')
    plt.title('Response Time by Endpoint', fontsize=14)
    plt.xlabel('Endpoint')
    plt.ylabel('Response Time (seconds)')
    
    # Подписи значений на столбцах
    for bar, rt in zip(bars, response_times):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                 f'{rt:.3f}s', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('requests_stats.png')
    plt.show()

if __name__ == '__main__':
    print("Сбор статистики...")
    stats = collect_stats()
    print(f"Получено {len(stats)} записей")
    plot_stats(stats)
    print("График сохранён как requests_stats.png")