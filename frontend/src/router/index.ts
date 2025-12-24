import { createRouter, createWebHistory } from "vue-router";

const Home = () => import("../pages/Home.vue");
const ProductList = () => import("../pages/product/ProductList.vue");
const ProductCreate = () => import("../pages/product/ProductCreate.vue");
const ProductManage = () => import("../pages/product/ProductManage.vue");
const CartPage = () => import("../pages/cart/CartPage.vue");
const OrderList = () => import("../pages/order/OrderList.vue");
const FavoriteList = () => import("../pages/favorite/FavoriteList.vue");
const ComplaintPage = () => import("../pages/complaint/ComplaintPage.vue");
const AdminDashboard = () => import("../pages/admin/AdminDashboard.vue");
const Login = () => import("../pages/auth/Login.vue");
const Register = () => import("../pages/auth/Register.vue");

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", name: "home", component: Home },
    { path: "/products", name: "products", component: ProductList },
    { path: "/products/new", name: "product-create", component: ProductCreate },
    { path: "/products/manage", name: "product-manage", component: ProductManage },
    { path: "/cart", name: "cart", component: CartPage },
    { path: "/orders", name: "orders", component: OrderList },
    { path: "/favorites", name: "favorites", component: FavoriteList },
    { path: "/complaints", name: "complaints", component: ComplaintPage },
    { path: "/admin", name: "admin", component: AdminDashboard },
    { path: "/login", name: "login", component: Login },
    { path: "/register", name: "register", component: Register },
  ],
});

export default router;
