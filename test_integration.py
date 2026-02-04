#!/usr/bin/env python3
"""
Script de test final pour l'intégration OpenClaw + LLM Router
"""

import asyncio
import httpx
import json

async def test_openclaw_integration():
    """Test l'intégration complète OpenClaw → LLM Router"""
    
    print("🦞 Test d'intégration OpenClaw + LLM Router")
    print("=" * 50)
    
    # Test via le container OpenClaw (simulation de requête agent)
    async with httpx.AsyncClient(timeout=30.0) as client:
        
        # Test 1: Vérifier que le routeur est accessible depuis OpenClaw network
        try:
            print("\n1️⃣ Test accès réseau OpenClaw → LLM Router...")
            response = await client.get(
                "http://llm-router:8000/",
                headers={"Authorization": "Bearer none"}
            )
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Routeur accessible: {data['name']}")
            else:
                print(f"   ❌ Erreur accès: {response.status_code}")
                return
        except Exception as e:
            print(f"   ❌ Erreur connexion: {e}")
            return
        
        # Test 2: Health check
        try:
            print("\n2️⃣ Test santé du système...")
            response = await client.get(
                "http://llm-router:8000/health",
                headers={"Authorization": "Bearer none"}
            )
            if response.status_code == 200:
                health = response.json()
                print(f"   ✅ État: {health['status']}")
                print(f"   🤖 Ollama: {health['ollama_available']}")
                print(f"   🧠 Gemini: {health['gemini_configured']}")
                print(f"   🌐 OpenRouter: {health['openrouter_configured']}")
            else:
                print(f"   ❌ Health check failed: {response.status_code}")
        except Exception as e:
            print(f"   ❌ Erreur health check: {e}")
        
        # Test 3: Requête simple (devrait utiliser Ollama)
        try:
            print("\n3️⃣ Test requête simple (routing vers Ollama)...")
            response = await client.post(
                "http://llm-router:8000/query",
                headers={"Authorization": "Bearer none", "Content-Type": "application/json"},
                json={
                    "prompt": "Dis bonjour en français",
                    "complexity": "simple",
                    "use_cache": False
                }
            )
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Modèle utilisé: {result['model_used']}")
                print(f"   📦 Provider: {result['provider']}")
                print(f"   ⚡ Latence: {result['latency_ms']:.0f}ms")
                print(f"   📝 Réponse: {result['response'][:100]}...")
            else:
                print(f"   ❌ Erreur requête: {response.status_code}")
                print(f"   📄 Erreur: {response.text}")
        except Exception as e:
            print(f"   ❌ Erreur requête: {e}")
        
        # Test 4: Requête complexe (devrait essayer OpenRouter)
        try:
            print("\n4️⃣ Test requête complexe (routing vers OpenRouter)...")
            response = await client.post(
                "http://llm-router:8000/query",
                headers={"Authorization": "Bearer none", "Content-Type": "application/json"},
                json={
                    "prompt": "Write a Python function that calculates factorial",
                    "complexity": "complex",
                    "requires_tools": True,
                    "use_cache": False
                }
            )
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Modèle utilisé: {result['model_used']}")
                print(f"   📦 Provider: {result['provider']}")
                print(f"   ⚡ Latence: {result['latency_ms']:.0f}ms")
                print(f"   📝 Réponse: {result['response'][:100]}...")
            else:
                print(f"   ⚠️ Erreur attendue (rate limit): {response.status_code}")
        except Exception as e:
            print(f"   ❌ Erreur requête: {e}")
        
        # Test 5: Vérifier les quotas
        try:
            print("\n5️⃣ Test système de quotas...")
            response = await client.get(
                "http://llm-router:8000/quotas",
                headers={"Authorization": "Bearer none"}
            )
            if response.status_code == 200:
                quotas = response.json()
                print(f"   ✅ Quotas fonctionnels:")
                for provider, data in quotas['quotas'].items():
                    print(f"      📊 {provider}: {data['used']}/{data['limit']} ({data['usage_percent']:.1f}%)")
            else:
                print(f"   ❌ Erreur quotas: {response.status_code}")
        except Exception as e:
            print(f"   ❌ Erreur quotas: {e}")

if __name__ == "__main__":
    asyncio.run(test_openclaw_integration())