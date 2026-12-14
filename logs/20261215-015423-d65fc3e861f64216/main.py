def sum_scores_by_course(records):
  
  dic = {}
 
  for course, score in records:
    if course in dic:
      dic[score] = dic[score] + score
    else:
      dic[score] = score
    return dic
  
      
  
    return None