#!/bin/bash
# Launcher script para Producción Musical (SoundForge Studio & La Forja)
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PORT=8085

echo "=========================================================="
echo "  🎛️ INICIANDO SUITE DE PRODUCCIÓN MUSICAL - SOUNDFORGE"
echo "=========================================================="
echo "Directorio: $DIR"

# Verificar si el puerto ya está en uso o lanzar un servidor python
if ! lsof -i :$PORT > /dev/null 2>&1; then
    echo "⚡ Arrancando servidor web en http://localhost:$PORT..."
    cd "$DIR"
    nohup /usr/bin/python3 -m http.server $PORT > /dev/null 2>&1 &
    sleep 1
fi

echo "🌐 Abriendo SoundForge Studio en tu navegador..."
open "http://localhost:$PORT"

echo "=========================================================="
echo "✨ Producción Musical lista en http://localhost:$PORT"
echo "=========================================================="
