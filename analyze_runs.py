#

from datetime import date, timedelta
import datetime
import csv
import numpy as np
import sys
import glob
import matplotlib.pyplot as plt
from scipy import stats
import seaborn as sns
from scipy.stats import spearmanr

def numOfDays(date1, date2):
  #check which date is greater to avoid days output in -ve number
    if date2 > date1:   
        return (date2-date1).days
    else:
        return (date1-date2).days
 
#figure out date conversion from filename
date1 = date(2024, 5, 13)
date2 = date(2024, 8, 30)
file1 = 15376838370
file2 = 16903226939
d= numOfDays(date1, date2)
f= file2-file1
conv = d/f

filename_I = sorted(glob.glob('./csv_files/*.csv'))
print(filename_I)
nfiles = len(filename_I)
av_lap = np.zeros(nfiles)
long_lap = np.zeros(nfiles)
practice_len = np.zeros(nfiles)
filenumber = np.zeros(nfiles).astype(int)
stationary = np.zeros(nfiles).astype(int)
total_distance = np.zeros(nfiles)
av_HR = np.zeros(nfiles)
av_pace  = np.zeros(nfiles)

for ifiles in np.arange(nfiles):
  print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
  print(filename_I[ifiles])
  a,b,c = filename_I[ifiles].partition('_')
  d,e,f = c.partition('_')
  g,h,i = f.partition('.')
  filenumber[ifiles] = int(g)
  print(filenumber[ifiles])

  #get data
  with open(filename_I[ifiles], mode ='r')as file:
    csvFile = csv.reader(file)
    data = list(csvFile)

  #setup arrays
  length = np.shape(data)[0]
  lap_times_sec = np.zeros(length-2)
  duration = data[length-1]
  print(duration[1])
  print(duration[1].split(":"))
  minutes, seconds = map(int, duration[1].split(":"))
  practice_len[ifiles] = minutes+(seconds/60.)

  #figure out if this is a staionary or running practice - use av pace
  temp =  (data[length-1])
  head, sep, tail = temp[4].partition(':')

  #get total distance
  total_distance[ifiles] = float(temp[3])
 
  #get average HR
  av_HR[ifiles] = float(temp[6])
 
  if (int(head) == 0):
    stationary[ifiles] = 1
    print("This is a stationary practice")
  else:
    stationary[ifiles] = 0
    print("This is a running practice")
    minutes, seconds = map(int, temp[4].split(":"))
    av_pace[ifiles] = minutes + (seconds/60.)
    print("av pace (minutes)",  av_pace[ifiles])
    print("distance", total_distance[ifiles])
    
  #gat all lap times
  for i in np.arange(1,length-1):
    temp = data[i]
    head, sep, tail = temp[1].partition('.')
    minutes, seconds = map(int, head.split(":"))
    lap_times_sec[i-1] = (minutes*60) + seconds

  #save av and longest lap 
  av_lap[ifiles] = np.average(lap_times_sec)
  long_lap[ifiles] = np.max(lap_times_sec)
  
print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

#separate out stationary and running practices
index = np.where(stationary == 1)
long_lap_stat = long_lap[index]
av_lap_stat = av_lap[index]
practice_len_stat = practice_len[index]
filenumber_stat = filenumber[index]

index = np.where(stationary == 0)
long_lap_run = long_lap[index]
av_lap_run = av_lap[index]
practice_len_run = practice_len[index]
filenumber_run= filenumber[index]
total_distance_run = total_distance[index]
av_pace_run = av_pace[index]
av_HR_run = av_HR[index]

filenumber_run2 = (np.arange(len(filenumber_run)).astype(int)+1)
print(filenumber_run2)
days_run = ((filenumber_run-np.min(filenumber_run))*conv)
print(days_run)
print("NEED TO FIGURE OUT HOW TO PLOT VS DATE NOT NUMBER OF DAYS")

#report data
#print("stationary practices")
#print("dates of practices")
#print(filenumber_stat)
#print("average juggle between drops for each practice")
#print(av_lap_stat)
#print("longest juggle between drops for each practice")
#print(long_lap_stat)
#print("practice length in minutes")
#print(practice_len_stat)

print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

print("running practices")
print("dates of practices")
print(filenumber_run2)
print("average juggle between drops for each practice")
print(av_lap_run)
print("longest juggle between drops for each practice")
print(long_lap_run)
print("practice length in minutes")
print(practice_len_run)
print("average pace")
print(av_pace_run)
print("total distance")
print(total_distance_run)
print("average HR")
print(av_HR_run)

print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

#plot points and do a straight line
p_pace=np.polyfit(filenumber_run2,av_pace_run,1)
p_lap =np.polyfit(filenumber_run2,av_lap_run,1)
p_dist=np.polyfit(filenumber_run2,total_distance_run,1)
p_HR = np.polyfit(filenumber_run2,av_HR_run,1)

fig, ax1 = plt.subplots()
fig.subplots_adjust(right=0.7)
ax1.plot(filenumber_run2, av_lap_run, ':sb', label='run: av. juggle (seconds)')
ax1.plot(filenumber_run2, p_lap[1]+(filenumber_run2*p_lap[0]), 'b')
ax2 = ax1.twinx()
ax2.plot(filenumber_run2, av_pace_run, ':sg', label='run: av. pace (min/mile)')
ax2.plot(filenumber_run2, p_pace[1]+(filenumber_run2*p_pace[0]), 'g')
ax3 = ax1.twinx()
ax3.plot(filenumber_run2, total_distance_run, ':sr', label='run: total distance (mile)')
ax3.plot(filenumber_run2, p_dist[1]+(filenumber_run2*p_dist[0]), 'r')
ax3.spines['right'].set_position(('axes',1.2))
ax4 = ax1.twinx()
ax4.plot(filenumber_run2, av_HR_run, ':sk', label='run: average HR')
ax4.plot(filenumber_run2, p_HR[1]+(filenumber_run2*p_HR[0]), 'k')
ax4.spines['right'].set_position(('axes',1.35))
ax1.set_xlabel("Workout")
ax1.set_ylabel("Av. time between drops (seconds)",color="blue")
ax2.set_ylabel("Av. pace (min/mile)",color="green")
ax3.set_ylabel("Total Distance",color="red")
ax4.set_ylabel("Average HR", color='black')
ax1.tick_params(axis='y',colors="blue")
ax2.tick_params(axis='y',colors="green")
ax3.tick_params(axis='y',colors="red")
ax4.tick_params(axis='y',colors="black")
ax2.spines['right'].set_color("green")
ax3.spines['right'].set_color("red")
ax3.spines['left'].set_color("blue")
ax4.spines['right'].set_color("black")
ax1.set_ylim([0,120])
ax2.set_ylim([8,12])
ax3.set_ylim([0,10])
ax4.set_ylim([60,180])
plt.savefig('av_juggle_pace_time_run2.png')

fig, ax1 = plt.subplots()
fig.subplots_adjust(right=0.75)
ax1.plot(days_run, av_lap_run, '-sb', label='run: av. juggle (seconds)')
ax2 = ax1.twinx()
ax2.plot(days_run, av_pace_run, '-sg', label='run: av. pace (min/mile)')
ax3 = ax1.twinx()
ax3.plot(days_run, total_distance_run, '-sr', label='run: total distance (mile)')
ax3.spines['right'].set_position(('axes',1.2))
ax1.set_xlabel("days since May 13th 2024(CONVERT TO DATES)")
ax1.set_ylabel("Av. time between drops (seconds)",color="blue")
ax2.set_ylabel("Av. pace (min/mile)",color="green")
ax3.set_ylabel("Total Distance",color="red")
ax1.tick_params(axis='y',colors="blue")
ax2.tick_params(axis='y',colors="green")
ax3.tick_params(axis='y',colors="red")
ax2.spines['right'].set_color("green")
ax3.spines['right'].set_color("red")
ax3.spines['left'].set_color("blue")
ax1.set_ylim([0,120])
ax2.set_ylim([8,12])
ax3.set_ylim([0,5])
plt.savefig('av_juggle_pace_time_run1.png')

p_drop_pace=np.polyfit(av_lap_run,av_pace_run,1)
coef, p = spearmanr(av_lap_run,av_pace_run)
fig, ax1 = plt.subplots()
ax1.plot(av_lap_run, av_pace_run, 'sb')
ax1.plot(av_lap_run, p_drop_pace[1]+(av_lap_run*p_drop_pace[0]), 'b', label='Pearson '+str(coef).zfill(7)+' p-val '+str(p).zfill(7))
ax1.set_xlabel("Average time between drops")
ax1.set_ylabel("Average pace")
ax1.set_xlim([0,120])
ax1.set_ylim([6,12])
ax1.legend()
plt.savefig('av_lap_vs_av_pace.png')

p_drop_HR=np.polyfit(av_lap_run,av_HR_run,1)
coef, p = spearmanr(av_lap_run,av_HR_run)
fig, ax1 = plt.subplots()
ax1.plot(av_lap_run, av_HR_run, 'sb')
ax1.plot(av_lap_run, p_drop_HR[1]+(av_lap_run*p_drop_HR[0]), 'b', label='Pearson '+str(coef).zfill(7)+' p-val '+str(p).zfill(7))
ax1.set_xlabel("Average time between drops")
ax1.set_ylabel("Average HR")
ax1.legend()
plt.savefig('av_lap_vs_av_HR.png')

print("!!!!!!!!!!!!!!!!!!!!!!!")
print("TO DO")
print("1. Fix dates")

