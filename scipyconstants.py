# lecture - 02--------------------------------------------------------------------------------------
# constants in scipy :- scipy is more focused on scientific implrmentations, it provides many build in scientific implementation , it provides many build in scientific constants : helpful in data  science .
# printing the constant value of pie--------------------------------

# from scipy import constants
# print(constants.pi)

# constants unit : all list of unit under the constants acn been seen with dir() function .

# from scipy import constants
# print(dir(constants))   

# unit categories : Metric , Binary , Mass , Angle , Time ,Length , Pressure , Volume , Speed , Temprature , Energy , Power , Force .

# Metric (SI) Prefixes :
# from scipy import constants
# print(constants.yotta) # 1e+24
# print(constants.zetta) # 1e+21
# print(constants.exa) #1e+18
# print(constants.peta) #1000000000000000.0
# print(constants.tera) #10000000000000.0
# print(constants.giga) #1000000000.0
# print(constants.mega) #1000000.0
# print(constants.kilo) #1000.0
# print(constants.hecto) #100.0
# print(constants.deka) #10.0
# print(constants.deci) #0.1
# print(constants.centi) #0.01
# print(constants.milli) #0.001
# print(constants.micro) #1e-06
# print(constants.nano) #1e-09
# print(constants.pico) #1e-12
# print(constants.femto) #1e-15
# print(constants.atto) #1e-18
# print(constants.zepto) #1e-21


# Binary prefixes :- 
# from scipy import constants
# print(constants.kibi) #1024
# print(constants.mebi) 
# print(constants.gibi)
# print(constants.tebi)
# print(constants.exbi)
# print(constants.zebi)
# print(constants.yobi)

# Mass :-------------------
# from scipy import constants
# print(constants.gram) #0.001
# print(constants.metric_ton) #1000.0
# print(constants.grain)
# print(constants.lb)
# print(constants.pound)
# print(constants.oz)
# print(constants.ounce)
# print(constants.stone)
# print(constants.long_ton)
# print(constants.short_ton)
# print(constants.troy_ounce)
# print(constants.troy_pound)
# print(constants.carat)
# print(constants.atomic_mass)
# print(constants.m_u)
# print(constants.u)

# Angle-------------------------------------------------------
# from scipy import constants
# print(constants.degree)#0.0174
# print(constants.arcmin)
# print(constants.arcminute)
# print(constants.arcsec)
# print(constants.arcsecond)

# Time -------------------------------------------------------
# from scipy import constants
# print(constants.minute) #60.0
# print(constants.hour)
# print(constants.day)
# print(constants.week)
# print(constants.year)
# print(constants.Julian_year)


# Length -----------------------------------------------------------
# from scipy import constants
# print(constants.inch) #0.0254
# print(constants.foot)
# print(constants.yard)
# print(constants.mile)
# print(constants.mil)
# print(constants.pt)
# print(constants.point)
# print(constants.survey_foot)
# print(constants.survey_mile)
# print(constants.nautical_mile)
# print(constants.fermi)
# print(constants.angstrom)
# print(constants.micron)
# print(constants.au)
# print(constants.astronomical_unit)
# print(constants.light_year)
# print(constants.parsec)


# pressure ---------------------------------------------------
# from scipy import constants
# print(constants.atm)
# print(constants.atmosphere)
# print(constants.bar)
# print(constants.torr)
# print(constants.mmHg)
# print(constants.psi)

# Volume :cubic meter--------------------------------------------------------
# from scipy import constants
# print(constants.litre)
# print(constants.liter)
# print(constants.gallon)
# print(constants.gallon_US)
# print(constants.gallon_imp)
# print(constants.fluid_ounce)
# print(constants.fluid_ounce_US)
# print(constants.fluid_ounce_imp)
# print(constants.barrel)
# print(constants.bbl)

# Speed : meter persec ----------------------------------------------------------------
# from scipy import constants
# print(constants.kmh)
# print(constants.mph)
# print(constants.mach)
# print(constants.speed_of_sound)
# print(constants.knot)

# Temperature : kelvin ----------------------------------------------------------------
# from scipy import constants
# print(constants.zero_Celsius)
# print(constants.degree_Fahrenheit)

# Energy :joules ---------------------------------------------------------------------------
# from scipy import constants
# print(constants.eV)
# print(constants.electron_volt)
# print(constants.calorie)
# print(constants.calorie_th)
# print(constants.calorie_IT)
# print(constants.erg)
# print(constants.Btu)
# print(constants.Btu_IT)
# print(constants.Btu_th)
# print(constants.ton_TNT)


# power,force : newton ------------------------------------------------------------------------
# from scipy import constants
# print(constants.dyn)
# print(constants.dyne)
# print(constants.lbf)
# print(constants.pound_force)
# print(constants.kgf)
# print(constants.kilogram_force)


# lecture - 03 --------------------------------------------------------------------------------------
# optimizers in scipy :-they are set of procedures define in scipy that either find the minimum valeu of a function or a root of an equation .
# optimizing function : all the algorithms which helps in minimizing the data .

# Root of an equation :- X + cos(X) , we will solve it via optimize . root function 
# this function takes two arguments : "fun" and x0------------------
# example :here we will find the root of the equation X + cos(X) : 

# from scipy.optimize import root 
# from math import cos

# def eqn(x):
#     return x+cos(x)
# myroot = root(eqn,0)
# print(myroot.x)

# here we want the info about not just about (x) but the whole root :--------------------------
# from scipy.optimize import root 
# from math import cos 

# def eqn(x):
#     return x+cos(x)
# myroot = root(eqn,0)
# print(myroot)

# minimizing the function or data :
# High points are called maxima and low points are called minima .
# finding the minima :
# we use scipy.optimize.minimize(). it uses 3 arguments : "fun" , x0 and method : it also has some legal values: "CG" , "BFGS", "NEWTON-CG","L-BFGS","TNC","COBYLA","SLSQP".
# call back : - functions called after each iteration of optimizations.

# example of the above : in which we will minimize the function : x^2 + x + 2 with  BFGS:------------
# from scipy.optimize import minimize

# def eqn(x):
#     return x**2 + x +2
# mymin = minimize(eqn,0,method="BFGS")
# print(mymin) 


# lecture - 04 --------------------------------------------------------------------------
# what  is sparse data  :- sparse data is the data that has mostly unused elements . like the elements that dont carry any info.
# sparse data example {1,0,2,0,0,3,0,0,0,0,4}
# Dense array : [2,5,6,3,8,9,1,6]
# How to work with sparse data .
# scipy has a module scipy.sparse function .there are 2 matrics in this sparse : CSC(compressed sparse column ) and CSR(commpressed sparse Row)

# CSR Matrics :- here we will create a CSR matrics from an array :
# import numpy as np 
# from scipy.sparse import csr_matrix
# harshal = np.array([0,0,0,0,0,0,1,2,0,0,4,9])
# print(csr_matrix(harshal))


# sparse matrics methods -------------------
# import numpy as np 
# from scipy.sparse import csr_matrix
# arr = np.array([[0,0,0],[0,0,0],[1,2,0],[0,4,9]])
# print(csr_matrix(arr).data)

# what if we want to count non zeroes , we can do this via count_nonzero method .
# import numpy as np 
# from scipy.sparse import csr_matrix
# arr = np.array([[0,0,0],[0,0,0],[1,2,0],[0,4,9]])
# print(csr_matrix(arr).count_nonzero())

# for removing the zero element from the matrix we will use eliminate_zeros(). 
# import numpy as np 
# from scipy.sparse import csr_matrix
# arr = np.array([[0,0,0],[0,0,0],[1,2,0],[0,4,9]])   
# arr_new = csr_matrix(arr)
# arr_new.eliminate_zeros()
# print(arr_new)


# eliminating duplicate entries with the sum_duplicates() method :-------------
# import numpy as np 
# from scipy.sparse import csr_matrix
# arr = np.array([[0,0,0],[0,0,0],[1,2,0],[0,4,9]])
# arr_new = csr_matrix(arr)
# arr_new.sum_duplicates()
# print(arr_new)

# here we will convert csr to csc with the tocsc() :-  
# import numpy as np 
# from scipy.sparse import csr_matrix
# arr = np.array([[0,0,0],[0,0,0],[1,2,0],[0,4,9]])
# new_arr = csr_matrix(arr).tocsc()
# print(new_arr)

# lecture - 05 
# working with graphs : we have a module name scipy.sparse.csgraph
# adjacency matrix : nXn matrix where n is the number of element in the graph .
# connect component : 
# import numpy as np 
# from scipy.sparse.csgraph import connected_components
# from scipy.sparse import csr_matrix
# sharad = np.array([[0,1,2],[1,0,0],[2,0,0]])
# newsharad = csr_matrix(sharad)
# print(connected_components(newsharad))


# Dijkstra method : for finding the sortest path in a graph from one element to another 
# it takes 3 arg :return_predecessors , indices , limit 
# here we will find the sortest path from element 1 to 2 : 
# import numpy as np 
# from scipy.sparse.csgraph import dijkstra
# from scipy.sparse import csr_matrix
# sharad = np.array([[0,1,2],[1,0,0],[2,0,0]])
# newsharad = csr_matrix(sharad)
# print(dijkstra(newsharad, return_predecessors = True,indices =0))

# floyd Warshall() : it is for finding the sortest path between all the pairs of elements .

# import numpy as np 
# from scipy.sparse.csgraph import floyd_warshall
# from scipy.sparse import csr_matrix
# sharad = np.array([[0,1,2],[1,0,0],[2,0,0]])
# newsharad = csr_matrix(sharad)
# print(floyd_warshall(newsharad, return_predecessors = True))

# Bellman_ford() method :- it is for finding the sortest path between all the pairs of elements but this method can handle negative as well
# import numpy as np 
# from scipy.sparse.csgraph import bellman_ford
# from scipy.sparse import csr_matrix
# sharad = np.array([[0,-1,2],[1,0,0],[2,0,0]])
# newsharad = csr_matrix(sharad)
# print(bellman_ford(newsharad,return_predecessors=True,indices=0))


# Depth first order :- it returns a depth first traversal froma node : it has 2 argu: the graph,starting element.
# import numpy as np 
# from scipy.sparse.csgraph import depth_first_order
# from scipy.sparse import csr_matrix
# sharad = np.array([[0,1,0,1],[1,1,1,1],[2,1,1,0],[0,1,0,1]])
# newsharad = csr_matrix(sharad)
# print(depth_first_order(newsharad,1))

# breadth_first_order() method :- it returns the breadth from a node :it has 2 argu: the graph,starting element.

import numpy as np 
from scipy.sparse.csgraph import breadth_first_order
from scipy.sparse import csr_matrix
sharad = np.array([[0,1,0,1],[1,1,1,1],[2,1,1,0],[0,1,0,1]])
newsharad = csr_matrix(sharad)
print(breadth_first_order(newsharad,1))