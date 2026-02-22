// DTO exports
// Add your DTO types here

export interface ApiResponse<T = any> {
  code: string;
  message: string;
  data?: T;
}

export interface UserDto {
  id: string;
  email: string;
  name: string;
  createdAt: number;
}
