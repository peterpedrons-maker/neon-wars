# avalia o elenco inteiro (3 por vez) e dá as notas:  bash avalia.sh <pasta de saída> [porta] [tipos]
case "$1" in ""|-*) echo "uso: bash avalia.sh <pasta de saída> [porta] [tipos]"; exit 1;; esac
A=$(cd "$(dirname "$0")" && pwd); P=$1; mkdir -p "$P"; export PORTA=${2:-8770} NODE_PATH=$(npm root -g); T=${3:-"afogado marujo ossada mineiro alabardeiro sineiro ama cortesao moleiro capataz guardiao sineira valenca prego jardineira cobrador mare3 beata matias santa escudeiro tratador carregador montador acendedor lavadeira marionete afogadac enfaixado costurado enfermeira cirurgiao bibliotecario"}
echo $T | tr ' ' '\n' | xargs -P 3 -I{} timeout 110 node "$A/avalia.cjs" "$P" {} | grep -v "ações"; /usr/bin/python3 "$A/avalia.py" "$P" $([ -n "$3" ] && echo $T | tr ' ' ',') $4
