coom_structure("product").
coom_feature("product","enabled","Bool",1,1).
coom_feature("product","value","num",1,1).
coom_precision("product","value",1).
coom_range("product","value",-2,2).

coom_behavior(0).
coom_context(0,"product").
coom_combinations(0,0,"enabled").
coom_combinations(0,1,"value").
coom_path("enabled",0,"enabled").
coom_path("value",0,"value").
coom_allow(0,(0,0),"True").
coom_allow(0,(1,0),"-1.5").
coom_unary("-1.5","-","1.5").
coom_allow(0,(0,1),"False").
coom_allow(0,(1,1),"1.5").
