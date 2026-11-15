from scipy.stats import norm
import numpy as np

def call_price(S, K, T, sigma, r, D): #solving Black-Scholes PDE
    d1 = (np.log(S/K) + (r - D + 1/2 * sigma ** 2) * T)/(sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    C = S * np.exp(-D*T) * norm.cdf(d1) - K * np.exp(-r*T) * norm.cdf(d2)
    return C

def put_price(S, K, T, sigma, r, D): #From put-call parity
    C = call_price(S, K, T, sigma, r, D)
    P = C - S * np.exp(-D*T) + K * np.exp(-r*T)
    return P


def vega(S, K, T, sigma, r, D): #dC/dsigma
    d1 = (np.log(S/K) + (r - D + 1/2 * sigma ** 2) * T)/(sigma * np.sqrt(T))
    v = S*np.exp(-D*T) * norm.pdf(d1) * np.sqrt(T)
    return v





    