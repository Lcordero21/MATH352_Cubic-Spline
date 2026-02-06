import numpy as np
from scipy import linalg
import sympy as sp
import matplotlib.pyplot as plt

def main() -> None:

    pt1:list = makePoint("first")
    pt2:list = makePoint ("second")
    pt3:list = makePoint ("third")
    pt4:list = makePoint ("fourth")

    # pt1:list = [1,2]
    # pt2:list = [3,4]
    # pt3:list = [5,-1]
    # pt4:list = [7,0]
    print("Points:",pt1,pt2,pt3,pt4)

    matrix = np.matrix([
        [pt1[0]**3,pt1[0]**2,pt1[0]**1,1,0,0,0,0,0,0,0,0,pt1[1]],
        [pt2[0]**3,pt2[0]**2,pt2[0]**1,1,0,0,0,0,0,0,0,0,pt2[1]],
        [0,0,0,0,pt2[0]**3,pt2[0]**2,pt2[0]**1,1,0,0,0,0,pt2[1]],
        [0,0,0,0,pt3[0]**3,pt3[0]**2,pt3[0]**1,1,0,0,0,0,pt3[1]], 
        [0,0,0,0,0,0,0,0,pt3[0]**3,pt3[0]**2,pt3[0]**1,1,pt3[1]],
        [0,0,0,0,0,0,0,0,pt4[0]**3,pt4[0]**2,pt4[0]**1,1,pt4[1]],
        [3*pt2[0]**2,2*pt2[0],1,0,-3*pt2[0]**2,-2*pt2[0],-1,0,0,0,0,0,0],
        [0,0,0,0,3*pt3[0]**2,2*pt3[0],1,0,-3*pt3[0]**2,-2*pt3[0],-1,0,0],
        [6*pt2[0],2,0,0,-6*pt2[0],-2,0,0,0,0,0,0,0],
        [0,0,0,0,6*pt3[0],2,0,0,-6*pt3[0],-2,0,0,0],
        [6*pt1[0],2,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,6*pt4[0],2,0,0,0]
    ])
    print("INITIAL MATRIX:")
    print(matrix)

    print("RREF OF MATRIX")
    b=sp.Matrix(matrix)
    rrefMatrix= np.matrix(sp.Matrix(b).rref()[0])
    print(rrefMatrix)

    print("EQUATIONS")
    rrefMatrix = np.array(rrefMatrix)
    a1,b1,c1,d1 = rrefMatrix[0][12],rrefMatrix[1][12],rrefMatrix[2][12],rrefMatrix[3][12]
    a2,b2,c2,d2 = rrefMatrix[4][12],rrefMatrix[5][12],rrefMatrix[6][12],rrefMatrix[7][12]
    a3,b3,c3,d3 = rrefMatrix[8][12],rrefMatrix[9][12],rrefMatrix[10][12],rrefMatrix[11][12]

    print(a1,"x**3 +",b1,"x**2 +",c1,"x +",d1,"\n",
          a2,"x**3 +",b2,"x**2 +",c2,"x +",d2,"\n",
          a3,"x**3 +",b3,"x**2 +",c3,"x +",d3)

    print("Now making the graph...")
    #Plotting Lines Below

    x = np.linspace(pt1[0]-5, pt4[0]+5)

    y1 = a1*x**3 + b1 * x**2 + c1 *x + d1
    filter1 = (x>pt1[0]) & (x<pt2[0])
    plt.plot(x[filter1],y1[filter1])

    y2 = a2*x**3 + b2 * x**2 + c2 *x + d2
    filter2 = (x>pt2[0]) & (x<pt3[0])
    plt.plot(x[filter2],y2[filter2])

    y3= a3*x**3 + b3 * x**2 + c3 *x + d3
    filter3 = (x>pt3[0]) & (x<pt4[0])
    plt.plot(x[filter3],y3[filter3])

    plt.plot(pt1[0],pt1[1], marker = 'o')
    plt.plot(pt2[0],pt2[1], marker = 'o')
    plt.plot(pt3[0],pt3[1], marker = 'o')
    plt.plot(pt4[0],pt4[1], marker = 'o')
    
    plt.show()





def makePoint(pointNum) -> list:
    x:int = int(input(f"What is your {pointNum} point's X?"))
    y:int = int(input(f"What is your {pointNum} point's Y?"))
    return [x,y]

if __name__ == "__main__":
    main()

#Note on using 1st derivative vs 2nd Derivative for 1st and last points: 
# Using the first derivative will create a less smooth transition between each line (at the break points specifically).
# Unfortunately my code is being a little wonky and there are weird breaks in the line (at least on my end), so I can't 
# fully test this theory. :(

