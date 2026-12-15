discrete("Size","int").
domain("Size",(1;2;3)).
type("root","product").
type("root.size[0]","Size").
index("root.size[0]",0).
parent("root.size[0]","root").
part("product").
default("root.size[0]","_constant_2").
