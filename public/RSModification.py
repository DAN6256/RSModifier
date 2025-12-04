import pandas as pd
import numpy as np

#Read restriction enzyme data and corresponding recognition site
EnzymeFile = pd.read_excel('RestrictionEnzymes.xlsx')
res = EnzymeFile['Enzyme'].values
recog = EnzymeFile['Sequence'].values

resEnzyme = [i for i in res if i is not np.nan]
recogSite = [i for i in recog if i is not np.nan]

#AMINO ACID SEQUENCES
Ala = ["GCT", "GCC", "GCA", "GCG"]               #Ala
Arg = ["CGT", "CGC", "CGA", "CGG", "AGA", "AGG"] #Arg
Asn = ["AAT", "AAC"]                             #Asn
Asp = ["GAT", "GAC"]                             #Asp
Cys = ["TGT", "TGC"]                             #Cys
Glu = ["GAA", "GAG"]                             #Glu
Gln = ["CAA", "CAG"]                             #Gln
Gly = ["GGT", "GGC", "GGA", "GGG"]               #Gly
His = ["CAT", "CAC"]                             #His
Ile = ["ATT", "ATC", "ATA"]                      #Ile
Leu = ["TTA", "TTG", "CTT", "CTC", "CTA", "CTG"] #Leu
Lys = ["AAA","AAG"]                              #Lys
#Met = ["ATG"]                                    #Met
Phe = ["TTT", "TTC"]                             #Phe
Pro = ["CCT", "CCC", "CCA", "CCG"]               #Pro
Ser = ["TCT", "TCC", "TCA", "TCG", "AGT", "AGC"] #Ser
Thr = ["ACT", "ACC", "ACA", "ACG"]               #Thr
#Trp = ["TGG"]                                    #Trp
Tyr = ["TAT", "TAC"]                             #Tyr
Val = ["GTT", "GTC", "GTA", "GTG"]               #Val

#aminoAcids = np.array(['A','R','N','D','C','E','Q','G','H','I','L','K','M','F','P','S','T','W','Y','V'])
aminoAcidsArray = [Ala,Arg,Asn,Asp,Cys,Glu,Gln,Gly,His,Ile,Leu,Lys,Phe,Pro,Ser,Thr,Tyr,Val]

#BASES
R = ['A', 'G'] #Purine
Y = ['T', 'C'] #Pyrimidine
W = ['A', 'T']
S = ['G', 'C']
M = ['A', 'C']
K = ['G', 'T']
H = ['A', 'T', 'C']
B = ['G', 'C', 'T']
V = ['G', 'A', 'C']
D = ['G', 'A', 'T']
N = ['G', 'A', 'T', 'C']

bases = np.array(['R','Y','W','S','M','K','H','B','V','D'])
basesArray = [R, Y, W, S, M, K, H, B, V, D]

#Check length of DNA Sequence
def CheckSequenceLen(sequence):
    lenSeq = len(sequence)
    msg = "DNA sequence is mutated or length of DNA sequence is invalid"
    if lenSeq%3 == 0:
        return "done"
    else:
        return msg

#Check start and end codons 
def StartEndCodonCheck(sequence, direction):
    if direction == "F":
        startCodon = sequence[0:3].lower()
        stopCodon = sequence[-3:].lower()
    elif direction == "R":
        startCodon = sequence[-3:][::-1].lower()
        stopCodon = sequence[0:3][::-1].lower()
        
    if stopCodon == "tag" or stopCodon == "tga" or stopCodon == "taa":
        if startCodon == "atg":
            return "1"
        else:
            return "Invalid Start Codon"
    else:
        return "Invalid Stop Codon"
        
#Checking the compatibilty of seq2modify and recogSiteCode when 'N' is present
#in recogSiteCode
def NInRecogSiteCompare(seq2modify, recogSiteCode):
    x = 0
    for i in recogSiteCode:
        if seq2modify[x] == i or i == 'N':
            x = x + 1
        else:
            return 0
            break
    if x == len(recogSiteCode):
        return 1    
    
#Modify the recognition site
def recogSiteModification(sequence, resEnzIndex):
    resEnz = resEnzyme[resEnzIndex]
    recogSiteCode = recogSite[resEnzIndex]
    lenSequence = len(sequence)
    lenRecogSite = len(recogSiteCode)
    origSequence = sequence
    #Loop through the gene sequence 
    for x in range(lenSequence - lenRecogSite + 1):
        seq2modify = sequence[x:x+lenRecogSite].upper()
        #Check if any special bases are in the recognition site
        for i in bases:
            while i in recogSiteCode:
                baseIndex = np.where(bases==i)[0][0]
                bInRecogIdx = recogSiteCode.find(i)
                #Compare the special base with sequence section and modify accordingly 
                for j in basesArray[baseIndex]:
                    if j == seq2modify[bInRecogIdx]:
                        recogSiteCode = recogSiteCode[:bInRecogIdx]+j+recogSiteCode[bInRecogIdx+1:]
        #Compare the modified recognition code with the section of the sequence         
        if seq2modify.lower() == recogSiteCode.lower():
            if lenRecogSite < 4:
                #NB: * shows the start and end of the restriction enzyme recognition site
                #ATG|C*AG|CT*C|TAG
                if x%3 == 1:
                    sequence = "Cannot modify recognition site"
                #ATG|CA*A|GCT*|TAG
                elif x%3 == 2:
                    for a in aminoAcidsArray:
                        if seq2modify[1:] in a:
                            for b in a:
                                if b == seq2modify[1:]:
                                    continue
                                else:
                                    sequence =  sequence[:x+1] + b + sequence[x+4:]
                                    break
                        else:
                            continue
                #ATG|*AGC|T*CG|TAG
                else:
                    for c in aminoAcidsArray:
                        if seq2modify[:-1] in c:
                            for d in c:
                                if d == seq2modify[:-1]:
                                    continue
                                else:
                                    sequence =  sequence[:x] + d + sequence[x+3:]
                                    break
                        else:
                            continue
            else:
                #ATG|C*GG|ATC*|CGA|TAG
                if x%3 == 1:
                    for a in aminoAcidsArray:
                        if seq2modify[x+2:x+5] in a:
                            for b in a:
                                if b == seq2modify[x+2:x+5]:
                                    continue
                                else:
                                    sequence =  sequence[:x+2] + b + sequence[x+5:]
                                    break
                        else:
                            continue
                #ATG|CA*G|GAT|C*TG|TAG
                elif x%3 == 2:
                    for c in aminoAcidsArray:
                        if seq2modify[x+1:x+4] in c:
                            for d in c:
                                if d == seq2modify[x+1:x+4]:
                                    continue
                                else:
                                    sequence =  sequence[:x+1] + d + sequence[x+4:]
                                    break
                        else:
                            continue
                #ATG|*GGA|TC*G|CGA|TAG
                else:
                    for e in aminoAcidsArray:
                        if seq2modify[:x+3] in e:
                            for f in e:
                                if f == seq2modify[:x+3]:
                                    continue
                                else:
                                    sequence =  sequence[:x] + f + sequence[x+3:]
                                    break
                        else:
                            continue

        #Special Case when there are Ns in the recognition site
        elif NInRecogSiteCompare(seq2modify, recogSiteCode) == 1:
            countOfNs = recogSiteCode.count('N')
            firstNPos = np.where(recogSiteCode=='N')[0][0]
            check = 0
            if x%3 == 0:
                for a in aminoAcidsArray:
                    if seq2modify[:x+3] in a:
                        for b in a:
                            if b == seq2modify[:x+3]:
                                continue
                            else:
                                sequence =  sequence[:x] + b + sequence[x+3:]
                                check = check + 1
                                break
                    else:
                        continue
            elif x%3 == 1:
                if firstNPos == 3:
                    for a in aminoAcidsArray:
                        if seq2modify[x+2:x+5] in a:
                            for b in a:
                                if b[0] == seq2modify[2]:
                                    continue
                                else:
                                    sequence =  sequence[:x+2] + b + sequence[x+5:]
                                    check = check + 1
                                    break
                        else:
                            continue
                elif firstNPos == 4:
                    for c in aminoAcidsArray:
                        if seq2modify[x+2:x+5] in c:
                            for d in c:
                                if d[0:2] == seq2modify[2:4]:
                                    continue
                                else:
                                    sequence =  sequence[:x+2] + d + sequence[x+5:]
                                    check = check + 1
                                    break
                        else:
                            continue
            elif x%3 == 2:
                if firstNPos == 2:
                    for a in aminoAcidsArray:
                        if seq2modify[x+1:x+4] in a:
                            for b in a:
                                if b[0] == seq2modify[1]:
                                    continue
                                else:
                                    sequence =  sequence[:x+1] + b + sequence[x+4:]
                                    check = check + 1
                                    break
                        else:
                            continue
                elif firstNPos == 3:
                    for c in aminoAcidsArray:
                        if seq2modify[x+1:x+4] in c:
                            for d in c:
                                if d[0:2] == seq2modify[1:3]:
                                    continue
                                else:
                                    sequence =  sequence[:x+1] + d + sequence[x+4:]
                                    check = check + 1
                                    break
                        else:
                            continue
            #looking at the end of the seq2modify in case looking at start is not fruitful
            if check == 0:
                LastBaseIdx = x+lenRecogSite-1
                if (LastBaseIdx)%3 == 2:
                    for a in aminoAcidsArray:
                        if seq2modify[-3:] in a:
                            for b in a:
                                if b == seq2modify[-3:]:
                                    continue
                                else:
                                    sequence =  sequence[:LastBaseIdx-2] + b + sequence[LastBaseIdx+1:]
                                    check = check + 1
                                    break
                        else:
                            continue
                elif (LastBaseIdx)%3 == 1:
                    if lenRecogSite < 5:
                        continue
                    else:
                        if recogSiteCode[-3] != "N":
                            for a in aminoAcidsArray:
                                if seq2modify[-5:-2] in a:
                                    continue
                                else:
                                    sequence =  sequence[:LastBaseIdx-4] + b + sequence[-2:]
                                    break
                elif (LastBaseIdx)%3 == 0:
                    if lenRecogSite < 4:
                        continue
                    else:
                        if recogSiteCode[-2] != "N":
                            for a in aminoAcidsArray:
                                if seq2modify[-4:-1] in a:
                                    continue
                                else:
                                    sequence =  sequence[:LastBaseIdx-3] + b + sequence[-1:]
                                    break
    if sequence == origSequence:
        sequence = "Could not modify sequence"

    return sequence
