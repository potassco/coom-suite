coom_structure("product").
coom_feature("product","bike","Bike",2,2).
coom_structure("Bike").
coom_feature("Bike","w","num",1,1).
coom_range("Bike","w",0,9).

coom_behavior(0).
coom_context(0,"product").
coom_default(0,"bike.w","4").
coom_path("bike.w",0,"bike").
coom_path("bike.w",1,"w").
coom_constant("4","int").
