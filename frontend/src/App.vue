
<template>
  <div class="container">
    <h1>AI Code Review Agent</h1>

    <input type="file" @change="handleFile" />

    <button @click="uploadFile">开始分析</button>

    <div v-if="result">
      <h2>AST 分析</h2>
      <pre>{{ result.ast_analysis }}</pre>

      <h2>AI 审查结果</h2>
      <pre>{{ result.ai_review }}</pre>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const file = ref(null)
const result = ref(null)

const handleFile = (e) => {
  file.value = e.target.files[0]
}

const uploadFile = async () => {
  if (!file.value) {
    alert('请选择文件')
    return
  }

  const formData = new FormData()
  formData.append('file', file.value)

  const res = await axios.post(
    'http://127.0.0.1:8000/review',
    formData
  )

  result.value = res.data
}
</script>

<style>
body {
  background: #f5f5f5;
  margin: 0;
  padding: 0;
  font-family: Arial;
}

.container {
  width: 900px;
  margin: auto;
  padding: 40px;
}

h1 {
  color: #222;
}

button {
  margin-top: 20px;
  padding: 12px 20px;
  border: none;
  background: black;
  color: white;
  cursor: pointer;
}

pre {
  background: white;
  padding: 20px;
  border-radius: 8px;
  white-space: pre-wrap;
  margin-top: 20px;
}
</style>
