package dao;

import java.util.ArrayList;
import model.Clothes;
import exception.ClothNotFoundException;

public interface ClothOperations {

    void addClothes(Clothes c);

    ArrayList<Clothes> getAllClothes();

    Clothes getClothesById(int id);

    void updateClothes(Clothes c) throws ClothNotFoundException;

    void deleteClothes(int id) throws ClothNotFoundException;

    boolean reduceStock(int clothId, int orderQty);
}
