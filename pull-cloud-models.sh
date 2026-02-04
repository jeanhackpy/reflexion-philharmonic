#!/bin/bash
# Script pour télécharger tous les modèles cloud Ollama et le fallback

echo "=== Téléchargement du modèle de fallback ==="
docker exec ollama ollama pull granite4:350m

echo ""
echo "=== Téléchargement des modèles cloud Ollama ==="
echo "Note: Les modèles cloud ne téléchargent que quelques bytes (fichiers de référence)"
echo ""

# Liste complète des 24 modèles cloud disponibles sur https://ollama.com/search?c=cloud
cloud_models=(
    "kimi-k2.5:cloud"
    "qwen3-vl:cloud"
    "ministral-3:cloud"
    "rnj-1:cloud"
    "qwen3-next:cloud"
    "nemotron-3-nano:cloud"
    "devstral-small-2:cloud"
    "deepseek-v3.1:cloud"
    "gemini-3-pro-preview:cloud"
    "devstral-2:cloud"
    "gemini-3-flash-preview:cloud"
    "glm-4.7:cloud"
    "cogito-2.1:cloud"
    "glm-4.6:cloud"
    "minimax-m2:cloud"
    "deepseek-v3.2:cloud"
    "minimax-m2.1:cloud"
    "kimi-k2-thinking:cloud"
    "kimi-k2:cloud"
    "mistral-large-3:cloud"
)

for model in "${cloud_models[@]}"; do
    echo "Pulling $model..."
    docker exec ollama ollama pull "$model"
    if [ $? -eq 0 ]; then
        echo "✓ $model téléchargé avec succès"
    else
        echo "✗ Erreur lors du téléchargement de $model"
    fi
    echo ""
done

echo ""
echo "=== Vérification des modèles installés ==="
docker exec ollama ollama list

echo ""
echo "=== Terminé ! ==="
