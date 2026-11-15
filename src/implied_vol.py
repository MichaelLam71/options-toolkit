from black_scholes import call_price, put_price, vega
import numpy as np
import math

def no_arbitrage_check(S, K, T, r, D, C, option_type):
    if option_type == 'call':
        lower = max(S*np.exp(-D*T) - K*np.exp(-r*T), 0)
        upper = S*np.exp(-D*T)
    else:
        lower = max(K*np.exp(-r*T) - S*np.exp(-D*T), 0)
        upper = K*np.exp(-r*T)
    return lower <= C <= upper

def implied_vol_newton(price, S, K, T, r, D, option_type, sigma0, tol = 1e-8, max_iter = 50):
    def f(sigma):
        if option_type == 'call':
            return call_price(S, K, T, sigma, r, D) - price
        else:
            return put_price(S, K, T, sigma, r, D) - price
    def fprime(sigma):
        return vega(S, K, T, sigma, r, D)

    def newton_raphson_solver(f, fprime, sigma0 = sigma0, tol = tol, max_iter = max_iter):
        sigma = sigma0
        iters = 0
        while iters < max_iter:
            new_sigma = sigma - f(sigma)/fprime(sigma)
            step = abs(new_sigma - sigma)
            sigma = new_sigma
            iters += 1
            if step < tol:
                break
        return sigma, iters
    
    return newton_raphson_solver(f, fprime, sigma0)

def implied_vol_bisect(price, S, K, T, r, D, low, high, option_type, tol = 1e-8, max_iter = 100):
    def f(sigma):
        if option_type == 'call':
            return call_price(S, K, T, sigma, r, D) - price
        else:
            return put_price(S, K, T, sigma, r, D) - price
    def bisection(f, low, high, tol = tol, max_iter = max_iter):
        iters = 0
        while high - low > tol and iters < max_iter:
            sigma = (high + low) / 2
            if f(sigma) >= 0:
                high = sigma
            else:
                low = sigma
            iters += 1
        return sigma, iters
    return bisection(f, low, high)

def implied_vol_hybrid(price, S, K, T, r, D, low, high, option_type, sigma0, tol = 1e-8, max_iters = 100):
    def f(sigma):
        if option_type == 'call':
            return call_price(S, K, T, sigma, r, D) - price
        else:
            return put_price(S, K, T, sigma, r, D) - price
    def fprime(sigma):
        return vega(S, K, T, sigma, r, D)
    
    def safeguarded_newton(low, high, sigma0 = sigma0, tol = tol, max_iters = max_iters):
        sigma = sigma0
        iters = 0
        while iters < max_iters:
            fx, v = f(sigma), fprime(sigma)
            if abs(v) > 1e-10 and math.isfinite(v):
                newton_sigma = sigma - fx/v
            else:
                newton_sigma = None

            if newton_sigma is None or not (low <= newton_sigma <= high):
                new_sigma = (low + high) / 2
            else:
                new_sigma = newton_sigma

            f_new = f(new_sigma)
            if f_new > 0:
                high = new_sigma
            else:
                low = new_sigma
            step = abs(new_sigma - sigma)
            sigma = new_sigma
            iters += 1
            if step < tol or high - low < tol:
                break
        return sigma, iters
    return safeguarded_newton(low, high, sigma0 = sigma0, tol = tol, max_iters = max_iters)





                
            



        















        



    
