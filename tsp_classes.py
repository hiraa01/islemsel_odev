import numpy as np
import matplotlib.pyplot as plt
import random
import copy
from typing import List, Tuple
import time

class City:
    """Şehir sınıfı - koordinatları ve ID'si ile"""
    def __init__(self, x: float, y: float, city_id: int):
        self.x = x
        self.y = y
        self.id = city_id
    
    def distance_to(self, other_city: 'City') -> float:
        """İki şehir arasındaki Öklid mesafesini hesaplar"""
        return np.sqrt((self.x - other_city.x)**2 + (self.y - other_city.y)**2)
    
    def __repr__(self):
        return f"City({self.id}: {self.x:.2f}, {self.y:.2f})"

class Individual:
    """Birey sınıfı - TSP rotasını temsil eder"""
    def __init__(self, cities: List[City]):
        self.cities = cities
        self.route = list(range(len(cities)))  # Şehir ID'lerinin sırası
        random.shuffle(self.route)  # Rastgele başlangıç rotası
        self.fitness = 0.0
        self.total_distance = 0.0
    
    def calculate_fitness(self) -> float:
        """Uygunluk fonksiyonu - toplam mesafeyi hesaplar"""
        total_distance = 0.0
        
        # Rota boyunca mesafeleri topla
        for i in range(len(self.route)):
            current_city = self.cities[self.route[i]]
            next_city = self.cities[self.route[(i + 1) % len(self.route)]]
            total_distance += current_city.distance_to(next_city)
        
        self.total_distance = total_distance
        # Uygunluk = 1 / mesafe (daha kısa mesafe = daha yüksek uygunluk)
        self.fitness = 1.0 / total_distance if total_distance > 0 else 0.0
        return self.fitness
    
    def copy(self) -> 'Individual':
        """Bireyin kopyasını oluşturur"""
        new_individual = Individual(self.cities)
        new_individual.route = self.route.copy()
        new_individual.fitness = self.fitness
        new_individual.total_distance = self.total_distance
        return new_individual
    
    def __repr__(self):
        return f"Individual(fitness={self.fitness:.4f}, distance={self.total_distance:.2f})"

class TournamentSelection:
    """Turnuva seçimi sınıfı"""
    def __init__(self, tournament_size: int = 3):
        self.tournament_size = tournament_size
    
    def select(self, population: List[Individual]) -> Individual:
        """Turnuva seçimi ile bir birey seçer"""
        # Rastgele tournament_size kadar birey seç
        tournament = random.sample(population, min(self.tournament_size, len(population)))
        
        # Turnuvadaki en iyi bireyi döndür
        best_individual = max(tournament, key=lambda x: x.fitness)
        return best_individual.copy()

class Crossover:
    """Çaprazlama operatörleri"""
    
    @staticmethod
    def order_crossover(parent1: Individual, parent2: Individual) -> Tuple[Individual, Individual]:
        """Order Crossover (OX) - TSP için uygun çaprazlama"""
        size = len(parent1.route)
        
        # Rastgele kesim noktaları seç
        start, end = sorted(random.sample(range(size), 2))
        
        # İlk çocuk
        child1_route = [-1] * size
        child1_route[start:end] = parent1.route[start:end]
        
        # Parent2'den eksik şehirleri ekle
        remaining_cities = [city for city in parent2.route if city not in child1_route[start:end]]
        idx = 0
        for i in range(size):
            if child1_route[i] == -1:
                child1_route[i] = remaining_cities[idx]
                idx += 1
        
        # İkinci çocuk
        child2_route = [-1] * size
        child2_route[start:end] = parent2.route[start:end]
        
        # Parent1'den eksik şehirleri ekle
        remaining_cities = [city for city in parent1.route if city not in child2_route[start:end]]
        idx = 0
        for i in range(size):
            if child2_route[i] == -1:
                child2_route[i] = remaining_cities[idx]
                idx += 1
        
        # Yeni bireyler oluştur
        child1 = Individual(parent1.cities)
        child1.route = child1_route
        child1.calculate_fitness()
        
        child2 = Individual(parent2.cities)
        child2.route = child2_route
        child2.calculate_fitness()
        
        return child1, child2

class Mutation:
    """Mutasyon operatörleri"""
    
    @staticmethod
    def swap_mutation(individual: Individual, mutation_rate: float = 0.1) -> Individual:
        """Swap mutasyonu - iki şehir pozisyonunu değiştirir"""
        if random.random() < mutation_rate:
            # Rastgele iki pozisyon seç
            pos1, pos2 = random.sample(range(len(individual.route)), 2)
            # Pozisyonları değiştir
            individual.route[pos1], individual.route[pos2] = individual.route[pos2], individual.route[pos1]
            individual.calculate_fitness()
        return individual
    
    @staticmethod
    def inversion_mutation(individual: Individual, mutation_rate: float = 0.1) -> Individual:
        """Inversion mutasyonu - rastgele bir bölümü ters çevirir"""
        if random.random() < mutation_rate:
            size = len(individual.route)
            start, end = sorted(random.sample(range(size), 2))
            # Seçilen bölümü ters çevir
            individual.route[start:end] = individual.route[start:end][::-1]
            individual.calculate_fitness()
        return individual
