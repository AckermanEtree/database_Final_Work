drop table if exists `Cart`;
drop table if exists Category;
drop table if exists Complaint;
drop table if exists Favorite;
drop table if exists `Order`;
drop table if exists OrderDetail;
drop table if exists Product;
drop table if exists user;
create table `Cart`
(
   cart_id              int not null auto_increment,
   product_id           int,
   user_id              int,
   quantity             int not null,
   add_time             datetime,
   primary key (cart_id)
);
create table Category
(
   category_id          int not null auto_increment,
   category_name        varchar(50) not null,
   description          text,
   primary key (category_id)
);

/* Seed categories */
insert into Category (category_name, description) values
('水果', '当季鲜果'),
('蔬菜', '产地直供蔬菜'),
('粮油', '特色粮油'),
('干货', '山货干货'),
('茶饮', '地方茶叶');
create table Complaint
(
   complaint_id         int not null auto_increment,
   order_id             int,
   user_id              int,
   type                 varchar(50) not null,
   reason               varchar(255),
   solution             varchar(255),
   status               int not null,
   create_time          datetime,
   primary key (complaint_id)
);
create table Favorite
(
   favorite_id          int not null auto_increment,
   product_id           int,
   user_id              int,
   fav_time             datetime not null,
   primary key (favorite_id)
);
create table `Order`
(
   order_id             int not null auto_increment,
   user_id              int,
   order_time           datetime not null,
   total_amount         decimal,
   status               int not null,
   address              varchar(200) not null,
   primary key (order_id)
);
create table OrderDetail
(
   detail_id            int not null auto_increment,
   order_id             int,
   product_id           int,
   quantity             int not null,
   unit_price           decimal not null,
   primary key (detail_id)
);
create table Product
(
   product_id           int not null auto_increment,
   category_id          int,
   user_id              int,
   product_name         varchar(100) not null,
   description          text,
   origin               varchar(100) not null,
   price                decimal not null,
   sales_period         varchar(50),
   status               int not null,
   create_time          datetime,
   primary key (product_id)
);
create index idx_product_name on Product
(
   product_name
);
create table user
(
   user_id              int not null auto_increment,
   username             varchar(50) not null,
   password             varchar(255) not null,
   real_name            varchar(20),
   phone                varchar(20) not null,
   role                 varchar(20) not null,
   status               int not null,
   violation_count      int,
   create_time          datetime,
   primary key (user_id)
);
alter table Cart add constraint FK_Cart_User foreign key (user_id)
      references user (user_id) on delete restrict on update restrict;
alter table Cart add constraint FK_Cart_Product foreign key (product_id)
      references Product (product_id) on delete restrict on update restrict;
alter table Complaint add constraint FK_Complaint_User foreign key (user_id)
      references user (user_id) on delete restrict on update restrict;
alter table Complaint add constraint FK_Complaint_Order foreign key (order_id)
      references `Order` (order_id) on delete restrict on update restrict;
alter table Favorite add constraint FK_Favorite_User foreign key (user_id)
      references user (user_id) on delete restrict on update restrict;
alter table Favorite add constraint FK_Favorite_Product foreign key (product_id)
      references Product (product_id) on delete restrict on update restrict;
alter table `Order` add constraint FK_Order_User foreign key (user_id)
      references user (user_id) on delete restrict on update restrict;
alter table OrderDetail add constraint FK_Detail_Order foreign key (order_id)
      references `Order` (order_id) on delete restrict on update restrict;
alter table OrderDetail add constraint FK_Detail_Product foreign key (product_id)
      references Product (product_id) on delete restrict on update restrict;
alter table Product add constraint FK_Product_User foreign key (user_id)
      references user (user_id) on delete restrict on update restrict;
alter table Product add constraint FK_Product_Category foreign key (category_id)
      references Category (category_id) on delete restrict on update restrict;


/*==============================================================*/
/* Executable Objects                                           */
/*==============================================================*/

/* View: Product detail */
create or replace view View_Product_Detail as
select
   p.product_id,
   p.product_name,
   p.price,
   p.origin,
   p.status,
   u.username as seller_name,
   c.category_name
from Product p
left join `user` u on p.user_id = u.user_id
left join Category c on p.category_id = c.category_id;

/* Procedure: user stats */
delimiter //
create procedure Proc_User_Stats(in target_user_id int)
begin
   select
      count(*) as total_orders,
      sum(total_amount) as total_spent
   from `Order`
   where user_id = target_user_id;
end //
delimiter ;

/* Trigger: complaint handled -> seller violation +1 */
delimiter //
create trigger Tri_Update_Violation
after update on Complaint
for each row
begin
   if new.status = 1 and old.status <> 1 then
      update `user`
      set violation_count = ifnull(violation_count, 0) + 1
      where user_id in (
         select p.user_id
         from OrderDetail od
         join Product p on p.product_id = od.product_id
         where od.order_id = new.order_id
      );
   end if;
end //
delimiter ;
