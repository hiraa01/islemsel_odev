import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for Docker
import matplotlib.pyplot as plt
import random
import time
from typing import List, Tuple
from tsp_classes import City, Individual, TournamentSelection, Crossover, Mutation

class GeneticAlgorithmTSP:
    """TSP için Genetik Algoritma sınıfı"""
    
    def __init__(self, 
                 cities: List[City],
                 population_size: int = 100,
                 tournament_size: int = 3,
                 crossover_rate: float = 0.8,
                 mutation_rate: float = 0.1,
                 max_generations: int = 1000,
                 elitism_count: int = 2):
        
        self.cities = cities
        self.population_size = population_size
        self.tournament_size = tournament_size
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.max_generations = max_generations
        self.elitism_count = elitism_count
        
        # Operatörler
        self.selection = TournamentSelection(tournament_size)
        self.crossover = Crossover()
        self.mutation = Mutation()
        
        # İstatistikler
        self.best_fitness_history = []
        self.avg_fitness_history = []
        self.best_individual = None
        
    def create_initial_population(self) -> List[Individual]:
        """Başlangıç popülasyonunu oluşturur"""
        population = []
        for _ in range(self.population_size):
            individual = Individual(self.cities)
            individual.calculate_fitness()
            population.append(individual)
        return population
    
    def evolve_generation(self, population: List[Individual]) -> List[Individual]:
        """Bir nesil evrimleştirir"""
        new_population = []
        
        # Elitizm - en iyi bireyleri koru
        sorted_population = sorted(population, key=lambda x: x.fitness, reverse=True)
        for i in range(self.elitism_count):
            new_population.append(sorted_population[i].copy())
        
        # Yeni bireyler oluştur
        while len(new_population) < self.population_size:
            # Ebeveyn seçimi
            parent1 = self.selection.select(population)
            parent2 = self.selection.select(population)
            
            # Çaprazlama
            if random.random() < self.crossover_rate:
                child1, child2 = self.crossover.order_crossover(parent1, parent2)
            else:
                child1, child2 = parent1.copy(), parent2.copy()
            
            # Mutasyon
            child1 = self.mutation.swap_mutation(child1, self.mutation_rate)
            child2 = self.mutation.inversion_mutation(child2, self.mutation_rate)
            
            new_population.extend([child1, child2])
        
        # Popülasyon boyutunu düzelt
        return new_population[:self.population_size]
    
    def run(self) -> Tuple[Individual, List[float], List[float]]:
        """Genetik algoritmayı çalıştırır"""
        print("🚀 TSP Genetik Algoritma Başlatılıyor...")
        print(f"📊 Parametreler:")
        print(f"   - Şehir sayısı: {len(self.cities)}")
        print(f"   - Popülasyon boyutu: {self.population_size}")
        print(f"   - Turnuva boyutu: {self.tournament_size}")
        print(f"   - Çaprazlama oranı: {self.crossover_rate}")
        print(f"   - Mutasyon oranı: {self.mutation_rate}")
        print(f"   - Maksimum nesil: {self.max_generations}")
        print("-" * 50)
        
        # Başlangıç popülasyonu
        population = self.create_initial_population()
        
        start_time = time.time()
        
        for generation in range(self.max_generations):
            # İstatistikleri hesapla
            fitness_values = [individual.fitness for individual in population]
            best_fitness = max(fitness_values)
            avg_fitness = np.mean(fitness_values)
            
            self.best_fitness_history.append(best_fitness)
            self.avg_fitness_history.append(avg_fitness)
            
            # En iyi bireyi güncelle
            best_individual = max(population, key=lambda x: x.fitness)
            if self.best_individual is None or best_individual.fitness > self.best_individual.fitness:
                self.best_individual = best_individual.copy()
            
            # İlerleme göster
            if generation % 50 == 0 or generation == self.max_generations - 1:
                print(f"Nesil {generation:4d}: En iyi uygunluk = {best_fitness:.6f}, "
                      f"Ortalama uygunluk = {avg_fitness:.6f}, "
                      f"En iyi mesafe = {1/best_fitness:.2f}")
            
            # Yeni nesil oluştur
            population = self.evolve_generation(population)
        
        end_time = time.time()
        print(f"\n✅ Algoritma tamamlandı! Süre: {end_time - start_time:.2f} saniye")
        print(f"🏆 En iyi çözüm mesafesi: {self.best_individual.total_distance:.2f}")
        
        return self.best_individual, self.best_fitness_history, self.avg_fitness_history

def create_random_cities(num_cities: int, width: int = 100, height: int = 100) -> List[City]:
    """Rastgele şehirler oluşturur"""
    cities = []
    for i in range(num_cities):
        x = random.uniform(0, width)
        y = random.uniform(0, height)
        cities.append(City(x, y, i))
    return cities

def create_predefined_cities() -> List[City]:
    """Önceden tanımlanmış şehirler (test için)"""
    cities_data = [
        (20, 20), (80, 20), (80, 80), (20, 80), (50, 50),
        (30, 30), (70, 30), (70, 70), (30, 70), (40, 60),
        (60, 40), (10, 50), (90, 50), (50, 10), (50, 90)
    ]
    
    cities = []
    for i, (x, y) in enumerate(cities_data):
        cities.append(City(x, y, i))
    
    return cities

def visualize_results(cities: List[City], 
                     best_individual: Individual, 
                     fitness_history: List[float], 
                     avg_fitness_history: List[float]):
    """Sonuçları görselleştirir"""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Sol grafik: En iyi rota
    ax1.set_title('🏆 En İyi TSP Rotası', fontsize=14, fontweight='bold')
    
    # Şehirleri çiz
    for city in cities:
        ax1.plot(city.x, city.y, 'ro', markersize=8)
        ax1.annotate(f'{city.id}', (city.x, city.y), xytext=(5, 5), 
                    textcoords='offset points', fontsize=8)
    
    # Rotayı çiz
    route = best_individual.route
    for i in range(len(route)):
        current_city = cities[route[i]]
        next_city = cities[route[(i + 1) % len(route)]]
        ax1.plot([current_city.x, next_city.x], 
                [current_city.y, next_city.y], 'b-', alpha=0.7, linewidth=2)
    
    ax1.set_xlabel('X Koordinatı')
    ax1.set_ylabel('Y Koordinatı')
    ax1.grid(True, alpha=0.3)
    ax1.set_aspect('equal')
    
    # Sağ grafik: Uygunluk evrimi
    ax2.set_title('📈 Uygunluk Evrimi', fontsize=14, fontweight='bold')
    generations = range(len(fitness_history))
    
    ax2.plot(generations, fitness_history, 'g-', linewidth=2, label='En İyi Uygunluk')
    ax2.plot(generations, avg_fitness_history, 'r-', linewidth=2, label='Ortalama Uygunluk')
    
    ax2.set_xlabel('Nesil')
    ax2.set_ylabel('Uygunluk Değeri')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('tsp_results.png', dpi=300, bbox_inches='tight')
    print("📊 Grafik 'tsp_results.png' dosyasına kaydedildi.")
    plt.close()  # Memory cleanup

def print_detailed_results(best_individual: Individual, cities: List[City]):
    """Detaylı sonuçları yazdırır"""
    print("\n" + "="*60)
    print("📋 DETAYLI SONUÇLAR")
    print("="*60)
    
    print(f"🏆 En İyi Mesafe: {best_individual.total_distance:.2f}")
    print(f"🎯 En İyi Uygunluk: {best_individual.fitness:.6f}")
    
    print(f"\n🗺️  En İyi Rota:")
    route = best_individual.route
    route_str = " → ".join([f"Şehir {city_id}" for city_id in route])
    print(f"   {route_str} → Şehir {route[0]} (başa dönüş)")
    
    print(f"\n📍 Şehir Koordinatları:")
    for city in cities:
        print(f"   Şehir {city.id}: ({city.x:.1f}, {city.y:.1f})")
    
    print(f"\n📊 Algoritma İstatistikleri:")
    print(f"   - Toplam şehir sayısı: {len(cities)}")
    import math
    print(f"   - Olası rota sayısı: {math.factorial(len(cities)-1)}")

if __name__ == "__main__":
    # Rastgele şehirler oluştur
    print("🎲 Rastgele şehirler oluşturuluyor...")
    cities = create_random_cities(15, width=100, height=100)
    
    # Alternatif: Önceden tanımlanmış şehirler
    # cities = create_predefined_cities()
    
    # Genetik algoritma parametreleri
    ga = GeneticAlgorithmTSP(
        cities=cities,
        population_size=100,
        tournament_size=3,
        crossover_rate=0.8,
        mutation_rate=0.1,
        max_generations=500,
        elitism_count=2
    )
    
    # Algoritmayı çalıştır
    best_individual, fitness_history, avg_fitness_history = ga.run()
    
    # Sonuçları görselleştir
    visualize_results(cities, best_individual, fitness_history, avg_fitness_history)
    
    # Detaylı sonuçları yazdır
    print_detailed_results(best_individual, cities)
    
    print(f"\n💾 Sonuçlar 'tsp_results.png' dosyasına kaydedildi.")
