import os
from collections import Counter

k = 3

inputseq = "ecoligenome.fna"
everykmer = "Every k-mer.txt"
kmerfr = "k-mers Frequency.txt"

files = [everykmer, kmerfr]


def getKmers():
    kmercounter=0
    if ((os.path.getsize(inputseq) != 0) and (os.path.getsize(inputseq) >= k)):
        prev = ""
        with open(inputseq, "r") as inputfile, open(everykmer, "w") as outfile:
            for line in inputfile:
                if line.startswith(">"):
                    continue      
                line = line.strip() 
                fulline = prev + line
                
                for i in range (0, len(fulline)-k+1,1):
                    outfile.write(fulline[i:i+k] + "\n")
                    kmercounter+=1
                    # Instead of using an embedded loop, use fulline[i:i+k]. 
                    # It reads the DNA bases from index i to i+k-1, which is a significantly faster method.
                        #kmer = fulline[i:i+k]
                        #kmers.append(kmer)
                prev = fulline[-(k-1):]  
        print(">> K-mers file is ready.")
        print(kmercounter, "k-mers of size", k , "have been found.")
    else:
        print("Error while trying to read the file.")
            
            
def countkmerfrequency():
    distinct = set()
    
    with open(everykmer, "r") as inputfile, open(kmerfr, "w") as outfile:
        #this function uses the everykmer document and creates a new file such as (4)
        
        #1) get distinct values and place them in a data stracture
        #2) count the frequency of each kmer
        #3) create a new document containing the occurances of each distinct kmer, sorted in descending order. 
        
        #1
        for line in inputfile:
            distinct.add(line.rstrip("\n"))
            
        allkmersDistinct = list(distinct)
        print("There are "+ str(len(allkmersDistinct))+ " distinct k-mers.")

        #2
        inputfile.seek(0) #Set inputfile index to 0
        counts = Counter(line.strip() for line in inputfile)
        
        #3
        for kmer, count in counts.most_common():
            outfile.write(f"{kmer} : {count}\n")
        
        
        print(">> Κ-mers Frequency.txt is ready.")

            
def main():
    getKmers()
    countkmerfrequency()
    

main()
        
        
        
    


    

