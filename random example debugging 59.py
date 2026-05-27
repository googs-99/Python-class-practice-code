# TODO: Declare any necessary variables here. 

file_in = input()
files = ["StudentInfo.tsv", "StudentInfo1.tsv", "StudentInfo2.tsv"]
for fname in files:

    with open(file_in, "r") as that:
        contents = that.read().strip().split("\n")
        #print(contents)
    write_out = []
    averages = []
    mid1 = 0
    mid2 = 0
    final = 0

    for line in contents:
        last, first, s1, s2, s3 = line.split("\t")

        s1 = int(s1)
        s2 = int(s2)
        s3 = int(s3)

        

        
        
        
        mid1 += s1
        mid2 += s2
        final += s3
        averages_gather = (s1 + s2 + s3) / 3
        #print(averages_gather)
        averages.append(averages_gather)
        
    #print(averages)

        if averages_gather >= 90:
            grades = "A" 
        elif averages_gather < 90 and averages_gather >= 80:
            grades = "B"
        elif averages_gather < 80 and averages_gather >= 70:
            grades = "C"
        elif averages_gather < 70 and averages_gather >= 60:
            grades = "D"
        else:
            grades = "F"
        write_out.append(f'{last}\t{first}\t{s1}\t{s2}\t{s3}\t{grades}\n')

    write_out.append(f'\n')
    mid1 = mid1 / len(contents)
    mid2 = mid2 / len(contents)
    final = final / len(contents)

    #print(the_report)
        


        
        #write_out.append(f'{last}\t{first}\t{s1}\t{s2}\t{s3}\t{grades}\n')
    write_out.append(f'Averages: midterm1 {mid1:.2f}, midterm2 {mid2:.2f}, final {final:.2f}\n')
    with open("report.txt", "w") as out:
        for line in write_out:
            out.write(f'{line}')

    
    with open("report.txt", "r") as check:
        print(check.read())
    # TODO: Read a file name from the user and read the tsv file here. 
    
    
    # TODO: Compute student grades and exam averages, then output results to a text file here. 