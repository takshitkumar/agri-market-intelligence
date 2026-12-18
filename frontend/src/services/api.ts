import type {Market} from '../types';
const BASE='http://127.0.0.1:8000/api';
async function request<T>(url:string, options?:RequestInit):Promise<T>{const r=await fetch(BASE+url,options);if(!r.ok) throw new Error((await r.json().catch(()=>({detail:'Request failed'}))).detail);return r.json()}
export const getMarkets=(crop:string)=>request<{markets:Market[];prototype:boolean}>(`/markets?crop=${encodeURIComponent(crop)}`);
export const recommend=(body:object)=>request<any>('/recommend',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
export const forecast=(crop:string,market:string)=>request<any>(`/forecast?crop=${crop}&market=${encodeURIComponent(market)}`);
export const adminMarkets=()=>request<any>('/admin/markets');
export const updateMarket=(id:string,body:object)=>request<any>(`/admin/markets/${id}`,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
