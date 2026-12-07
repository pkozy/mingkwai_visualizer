
if [[ -n "$1" ]]; then
	grep "r\":\"$1" ~/union/mk/mingkwai_visualizer/files/mk_graph_decomps.json;
else 
	echo "enter a character";
fi
