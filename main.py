import math
import random
import numpy as np


def func(x):
    return x * np.cos(7*x) + np.sin(3*x)

# Parámetros del algoritmo
problem_resolution = 0.25
initial_population = 10
max_population = 30
crossing_threshold = 0.2
individual_mut_threshold = 0.2
gene_mut_threshold = 0.25
iterations = 100

# intervalos de la función
a = 20
b = 22


# Variables globales derivadas
func_range = b - a
system_resolution = None

# FUNCIONES DEL ALGORITMO GENÉTICO
# Devuelve la resolución del sistema y el número de bits necesarios
def calculateResolutionBits(problem_res=problem_resolution, f_range=func_range):
    global system_resolution
    
    problem_points = math.ceil(f_range / problem_res) + 1
    bits = math.ceil(math.log2(problem_points))
    
    system_points = 2**bits
    sys_resolution = f_range / (system_points - 1)
    
    system_resolution = sys_resolution
    
    return sys_resolution, bits

# Crear un individuo aleatorio
def createIndividual(bytes_length):
    return [random.randint(0, 1) for i in range(bytes_length)]

# Generar población inicial
def initiaPoblationGenerate(bytes_length, init_pop=initial_population):
    return [createIndividual(bytes_length) for i in range(init_pop)]

# Convertir un valor binario a entero
def binaryToInt(value):
    return int("".join(map(str, value)), 2)

# Calcular el fenotipo de un individuo
def calculatePhenotype(individual):
    if system_resolution is None:
        raise ValueError("The solution to the system has not been found")
    
    index = binaryToInt(individual)
    return a + (index * system_resolution)
