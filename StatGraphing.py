import numpy as np 
import random
import matplotlib.ticker as mticker
from matplotlib import pyplot as plt
from scipy.stats import norm
from scipy.stats import t
from decimal import Decimal


'''
# * T Curve and Norm Curve
# domain = np.linspace(-3, 3, 2000)
# plt.plot(domain, norm.pdf(domain, 0, 1))
# plt.title("Standard Normal")
# plt.xlabel("Value")
# plt.ylabel("Density")
# plt.show()

# domain = np.linspace(-3, 3, 2000)
# plt.plot(domain, t.pdf(domain, 2, 0, 1))
# plt.title("T Curve")
# plt.xlabel("SD Away")
# plt.ylabel("Probability")
# plt.show()
'''

# * Important Methods:
def sign(num):
    if num < 0:
        return -1
    elif num > 0:
        return 1
    else:
        return 0

def countDigits(num):
    count = len(str(num).replace('.', ''))
    return count

def calculateMean(sample):
    sum = 0
    for i in range(len(sample)):
        sum += sample[i]
    return sum / len(sample)

def calculateStandardDeviation(sample, sampleMean):
    sum = 0
    for i in range(len(sample)):
        sum += (sample[i] - sampleMean) ** 2
    variance = sum / (len(sample) - 1)
    return variance ** 0.5


def calculateDF(n1, n2, sd1, sd2):
    numerator = ((sd1 ** 2)/n1 + (sd2 ** 2)/n2) ** 2
    denominator = (1/(n1 - 1)) * (((sd1 ** 2)/n1) ** 2) + (1/(n2 - 1)) * (((sd2 ** 2)/n2) ** 2)
    df = numerator/denominator
    return df
    

def calcConfidenceInterval(stat, sampleSize, sd, confidenceLevel):
    pointEstimate = stat
    tstar = t.ppf((1-confidenceLevel/100)/2, sampleSize - 1)
    sigma = sd/(sampleSize ** 0.5)
    MOE = tstar * sigma
    return pointEstimate, abs(MOE)

def calcTSSignificanceTest(stat, sampleSize, sd1, sd2):
    sigma = ((sd1 ** 2)/sampleSize + (sd2 ** 2)/sampleSize) ** 0.5
    testStat = stat/sigma
    pvalue = t.cdf(testStat, calculateDF(sampleSize, sampleSize, sd1, sd2))
    return testStat, pvalue 

# * List Creation:
genres = ["Politics", "Gaming", "Technology", "Sports", "Entertainment"]
gamingList = []
politicsList = []
techList = []
sportsList = []
entertainmentList = []
combinedLists = [politicsList, gamingList, techList, sportsList, entertainmentList]
# for i in range(len(combinedLists)):
#     for j in range(1000):
#         if(i % 2 == 0):
#             combinedLists[i].append(random.randint(1, 9))
#         else:
#             combinedLists[i].append(random.randint(2, 10))

sampleSize = 50
# gamingSample = random.sample(gamingList, sampleSize)
# politicsSample = random.sample(politicsList, sampleSize)
# techSample = random.sample(techList, sampleSize)
# sportsSample = random.sample(sportsList, sampleSize)
# entertainmentSample = random.sample(entertainmentList, sampleSize)
# combinedSamples = [gamingSample, politicsSample, techSample, sportsSample, entertainmentSample]
gamingSample = [5.8305385,5.87034925,6.19616125,5.744926,5.97142675,5.8305385,6.081952806,6.13636975,5.712434875,5.7541525,5.87034925,6.081952806,6.081952806,6.4054594,5.8305385,5.87034925,6.565722625,5.744926,6.214852,6.565722625,6.3125005,5.712434875,5.8736575,5.87034925,6.214852,6.761065,6.3125005,6.761065,5.7541525,5.87034925,6.761065,6.081952806,5.712434875,6.0563035,6.391343125,6.4054594,6.4054594,6.4054594,5.87034925,6.214852,6.565722625,5.7541525,6.4054594,5.8736575,5.8305385,5.712434875,5.97142675,6.19616125,6.391343125,5.8305385]
politicsSample = [5.9411305,5.379796,5.9440615,5.234275,5.998816,5.23947408,4.4496181,5.9440615,5.533980625,5.998816,5.536846,6.172462,4.495292738,5.234275,5.155538335,5.2126768,5.2886515,4.7700055,5.9411305,4.7700055,5.989504375,5.949967273,4.7700055,5.232136,4.335842125,4.9191475,5.493905875,5.155538335,5.6569285,5.949967273,5.654944783,6.682870785,5.313392875,5.828923,4.6233415,4.7611,5.671572625,5.155538335,5.3458885,5.9088475,5.5926865,5.671572625,5.473437012,5.2126768,4.8034459,4.8765835,5.71846525,4.88541925,5.949967273,4.21701175]
techSample = [5.88026575,5.3893135,6.4787965,5.331794397,6.252892,6.538771,6.3595234,5.901280962,6.0749398,5.780828929,6.526144112,5.803498,6.6284344,5.86492075,6.224208133,6.451592918,5.741709848,5.6441521,6.353596643,5.948765875,5.7448558,5.60372004,6.5821195,5.640076,6.353596643,5.780828929,5.7098575,5.901280962,6.274693,5.331794397,5.9017195,5.88026575,5.5741555,6.9284665,5.460749875,6.451592918,6.451592918,5.95321525,6.526144112,6.8104063,6.2816095,5.816891116,6.538771,6.07932325,6.096490101,6.649067125,6.187351,6.274693,5.948765875,6.186433375]
entertainmentSample = [6.2981812,6.739228,6.8003596,6.394159865,6.3292555,6.711451,6.144688211,6.551943625,6.2064937,4.8526552,6.248863,6.0586075,6.0586075,7.6108987,6.144688211,7.39199125,6.5745631,5.6232055,6.275269,5.87505025,6.3979795,5.973943375,6.4770886,5.407299437,6.6925774,6.2641486,4.884718,6.413721386,5.1588895,7.30628425,6.144688211,5.468233503,7.7688865,5.8645225,5.644675,7.15441407,6.4029385,6.248863,6.05313325,6.8302195,5.20866325,6.530275,7.9488415,6.8165578,6.19774525,5.701474,6.8003596,6.076729,6.0123259,6.5731771]
sportsSample = [7.053677875,6.3204265,6.235728625,6.235728625,6.1895431,6.095988127,5.3748505,6.247460125,5.5680958,5.527828,6.670397125,5.54975929,5.527828,6.0828877,7.09049725,6.01378075,5.72929,7.27452325,5.538853,5.519747125,6.235728625,5.5680958,5.8638232,7.3496359,6.095988127,6.045826,6.095988127,6.246676,6.327925,6.3042625,7.3496359,6.3517159,5.646701125,6.247460125,6.0828877,6.235728625,5.826188431,5.365189,6.08645575,7.97410225,5.7489445,5.646701125,7.591672,6.670397125,6.3042625,6.246676,4.994353,6.3042625,5.54975929,6.7061368]
combinedSamples = [politicsSample, gamingSample, techSample, sportsSample, entertainmentSample]
sampleMeans = []
sampleSDs = []
# print(calculateStandardDeviation(gamingSample, calculateMean(gamingSample)))
# print(calculateStandardDeviation(politicsSample, calculateMean(politicsSample)))
# print(calculateStandardDeviation(entertainmentSample, calculateMean(entertainmentSample)))




# * Calculate Confidence Intervals:
count = 1
plt.figure(count)
y = []
x = []
xerr = []
for i in range(len(combinedSamples)):
    stat = calculateMean(combinedSamples[i])
    sampleMeans.append(stat)
    sampleSD = calculateStandardDeviation(combinedSamples[i], stat)
    sampleSDs.append(sampleSD)
    pointEstimate, MOE = calcConfidenceInterval(stat, sampleSize, sampleSD, 95)
    y.append(2 + 2 * i)
    x.append(pointEstimate)
    xerr.append(MOE)


# * Plot Confidence Intervals:

plt.errorbar(x, y, None, xerr, fmt='o', linewidth=2, capsize=7)

plt.xlim(3, 8)
plt.ylim(0, 12)
plt.xticks(np.arange(4, 8))
plt.yticks(np.arange(1, 12))
# plt.set(xlim=(0, 8), xticks=np.arangeo(1, 8),
#        ylim=(0, 12), yticks=np.arange(1, 12))

plt.title("Sentiment Score Confidence Intervals")
plt.xlabel("Sentiment Score")
plt.yticks(y, genres)
for i in range(5):
    roundedLowerBound = str(round(x[i] - xerr[i], 3))
    roundedUpperBound = str(round(x[i] + xerr[i], 3))
    if(countDigits(roundedLowerBound) == 3):
        roundedLowerBound = roundedLowerBound + "0"
    elif(countDigits(roundedLowerBound) == 2):
        roundedLowerBound = roundedLowerBound + "00"
    
    if(countDigits(roundedUpperBound) == 3):
        roundedUpperBound = roundedUpperBound + "0"
    elif(countDigits(roundedUpperBound) == 2):
        roundedUpperBound = roundedUpperBound + "00"
    
    plt.text(x = x[i] - 0.4, y = y[i] + 0.4, s = ("(" + roundedLowerBound + "," + roundedUpperBound + ")"))

count += 1
# * Signficance Tests:
for i in range(len(sampleMeans)):
    for j in range(i+1, len(sampleMeans)):
        plt.figure(count)
        SD = calculateDF(sampleSize, sampleSize, sampleSDs[i], sampleSDs[j])
        testStat, pvalue = calcTSSignificanceTest(sampleMeans[i] - sampleMeans[j], sampleSize, sampleSDs[i], sampleSDs[j])
        testStat = round(testStat, 3)
        domain = np.arange(-3.5, 3.5, 0.01)
        alphaStat = t.ppf(0.05, SD)
        plt.xlim(-8.5, 8.5)
        plt.xticks(np.arange(-8, 9), fontsize = '20')
        plt.title("Significance Test For " + genres[i] + "-" + genres[j], fontsize = '30')
        plt.xlabel("Test Statistic", fontsize = '24')
        plt.yticks(np.linspace(0, 0.4, 9), fontsize = '20')
        plt.ylabel("Probability", fontsize = '24')
        plt.plot(domain, t.pdf(domain, SD), color='black', linestyle = '-')
        plt.hlines(y = t.pdf(-3.5, SD), xmin = -3.5, xmax = 3.5, color = 'black', linestyle='-')
        # '-', '--', '-.', ':', 'None', ' ', '', 'solid', 'dashed', 'dashdot', 'dotted'
        plt.vlines(x = alphaStat, ymin = t.pdf(-3.5, SD), ymax = t.pdf(alphaStat, SD), color = 'blue', linestyle = "-") 
        # if(sign(testStat) == 1):
        #     plt.vlines(x = testStat + 0.01, ymin = t.pdf(-3.5, SD), ymax = t.pdf(testStat, SD), color = 'black', linestyle= '--')
        #     # plt.vlines(x = -1 * testStat - 0.01, ymin = t.pdf(-3.5, SD), ymax = t.pdf(testStat, SD), color = 'black', linestyle= '--')

        #     # plt.fill_between(x=np.arange(-3.5, -1 * testStat, 0.01), 
        #     #             y1= t.pdf(np.arange(-3.5,-1 * testStat, 0.01), SD) ,
        #     #             facecolor='red',
        #     #             alpha=0.25)
        
        #     plt.fill_between(x=np.arange(testStat, 3.5, 0.01), 
        #                 y1= t.pdf(np.arange(testStat, 3.5, 0.01), SD) ,
        #                 facecolor='red',
        #                 alpha=0.25)
        # else:
        plt.vlines(x = testStat - 0.01, ymin = t.pdf(-3.5, SD), ymax = t.pdf(testStat, SD), color = 'black', linestyle= '--')
            # plt.vlines(x = -1 * testStat + 0.01, ymin = t.pdf(-3.5, SD), ymax = t.pdf(testStat, SD), color = 'black', linestyle= '--')

        plt.fill_between(x=np.arange(-3.5, testStat, 0.01), 
                        y1= t.pdf(np.arange(-3.5, testStat, 0.01), SD) ,
                        facecolor='red',
                        alpha=0.25)
        
        # plt.fill_between(x=np.arange(-1 * testStat, 3.5, 0.01), 
        #                 y1= t.pdf(np.arange(-1 * testStat, 3.5, 0.01), SD) ,
        #                 facecolor='red',
        #                 alpha=0.25)
            
        plt.text(x=(testStat - 0.13), y=-0.013, s = "t = " + str(testStat), size = '26')
        # plt.text(x=(-1 * testStat - 0.13), y=-0.013, s = "t = " + str(-1 * testStat))
        if(countDigits(round(pvalue, 5)) == 2):
            # pvalue = round(pvalue, 12)
            plt.text(x=-8.25, y=0.3, s= f"P-value = {pvalue:.12f}", size = '26')
            plt.text(x=1.3, y=0.3, s= "Blue Line is Alpha Level", size = '26')

        else:
            # pvalue = round(pvalue, 5)
            plt.text(x=-3, y=0.3, s= f"P-value = {pvalue:.5f}")
            plt.text(x=1.5, y=0.3, s= "Blue Line is Alpha Level")

        count += 1

plt.show()


'''
# * MULTIPLE PLOTS
y1 = [2, 4, 6, 8, 10]
x1 = [3.6, 5, 4.2, 2.5, 4]
xerr = [0.9, 1.2, 0.5, 1.5, 1]
x2 = np.linspace(0.0, 2.0)
y2 = np.cos(2 * np.pi * x2)

fig, (ax1, ax2) = plt.subplots(2, 1)
fig.suptitle('Confidence Intervals and Signficance Tests')

ax1.errorbar(x1, y1, None, xerr, fmt='o', linewidth=2, capsize=6)
ax1.set(xlim=(0, 8), xticks=np.arange(1, 8),
       ylim=(0, 12), yticks=np.arange(1, 12))
ax1.set_xlabel("Sentiment Score")
ax1.set_yticks(y1, ["Gaming", "Politics", "Technology", "Sports", "Entertainment"])
for i in range(5):
    ax1.text(x = x1[i] - 0.2, y = y1[i] + 0.4, s = ("(" + str(x1[i] - xerr[i]) + "," + str(x1[i] + xerr[i]) + ")"))


sampleSize = 100

domain = np.arange(-3.5, 3.5, 0.01)
ax2.set_xlabel("Test Statistic")
ax2.set_ylabel("Probability")
ax2.plot(domain, t.pdf(domain, sampleSize - 1), color='b')
ax2.hlines(y = t.pdf(-3.5, sampleSize - 1), xmin = -3.5, xmax = 3.5, color = 'b', linestyle='-')
ax2.vlines(x = -2.01, ymin = t.pdf(-3.5, sampleSize - 1), ymax = t.pdf(-2, sampleSize - 1), color = 'b', linestyle= '-')

ax2.fill_between(x=np.arange(-3.5,-2,0.01), 
                 y1= t.pdf(np.arange(-3.5,-2,0.01), sampleSize - 1) ,
                 facecolor='black',
                 alpha=0.9)

ax2.text(x=-0.25, y=0.15, s= "Genre")
ax2.text(x=-2.1, y=-0.015, s = "t = -2")
ax2.text(x=-3.3, y=0.04, s= "P-value = 0.025")

plt.show()
'''

