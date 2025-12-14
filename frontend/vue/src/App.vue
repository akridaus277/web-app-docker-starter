<template>
  <div id="app">
    <h1>Daftar Items</h1>

    <!-- Form untuk menambah item -->
    <form @submit.prevent="addItem">
      <input v-model="newItem.name" placeholder="Nama" required />
      <input v-model="newItem.description" placeholder="Deskripsi" />
      <input v-model.number="newItem.price" type="number" placeholder="Harga" step="0.01" required />
      <input v-model.number="newItem.tax" type="number" placeholder="Pajak" step="0.01" required />
      <button type="submit">Tambah Item</button>
    </form>

    <!-- Daftar items -->
    <ul>
      <li v-for="item in items" :key="item.id || item.name">
        {{ item.name }} - {{ item.description }} - Rp{{ item.price.toFixed(2) }} (Tax: Rp{{ item.tax.toFixed(2) }})
      </li>
    </ul>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import axios from 'axios';

// Ambil base URL dari environment (akan dibaca di runtime)
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;
console.log("API_BASE_URL : ",API_BASE_URL);

const apiClient = axios.create({
  baseURL: API_BASE_URL
});

export default {
  name: 'App',
  setup() {
    const items = ref([]);
    const newItem = ref({
      name: '',
      description: '',
      price: null,
      tax: null
    });


    const fetchItems = async () => {
      try {
        const response = await apiClient.get('/items/');
        items.value = response.data;
      } catch (error) {
        console.error("Gagal mengambil data:", error);
      }
    };

    const addItem = async () => {
      try {
        await apiClient.post('/items/', newItem.value);
        newItem.value = { name: '', description: '', price: null, tax: null };
        await fetchItems(); // Refresh daftar setelah tambah
      } catch (error) {
        console.error("Gagal menambah item:", error);
      }
    };

  

    onMounted(() => {
      fetchItems();
    });

    return {
      items,
      newItem,
      addItem
    };
  }
};
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  padding: 30px;
}

input {
  margin-right: 10px;
  padding: 5px;
}

button {
  padding: 5px 10px;
}
</style>
