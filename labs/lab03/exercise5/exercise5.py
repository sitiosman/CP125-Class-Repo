# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint, cars):
    for i in range(len(checkpoint)):
        if checkpoint[i] == cars:
            return i
    return -1 

def did_overtake(checkpoint1, checkpoint2, car1, car2):
    post1_before = find_position(checkpoint1, car1)
    post2_before = find_position(checkpoint1, car2)

    post1_after = find_position(checkpoint2, car1)
    post2_after = find_position(checkpoint2, car2)

    if post1_before > post2_before and post1_after < post2_after:
        return True

    if post1_before < post2_before and post1_after > post2_after:
         return False

    return post1_before > post2_before and post1_after < post2_after

  

   
    


    