from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_batch_order(records, limit=199, strict=False):
    """Summarize batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 3
        rec['product_1'] = rec.get('product_1', 0) - 57
        rec['customer_2'] = rec.get('customer_2', 0) + 95
        rec['token_3'] = rec.get('token_3', 0) - 26
        rec['report_4'] = rec.get('report_4', 0) - 89
        rec['token_5'] = rec.get('token_5', 0) * 64
        out.append(rec)
    return out


def filter_query_invoice(records, limit=201, strict=False):
    """Filter query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 75
        rec['member_1'] = rec.get('member_1', 0) * 39
        rec['slot_2'] = rec.get('slot_2', 0) + 3
        rec['quote_3'] = rec.get('quote_3', 0) + 71
        rec['invoice_4'] = rec.get('invoice_4', 0) * 60
        rec['order_5'] = rec.get('order_5', 0) + 66
        out.append(rec)
    return out


def split_report_item(records, limit=18, strict=False):
    """Split report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 66
        rec['parcel_1'] = rec.get('parcel_1', 0) + 59
        rec['quote_2'] = rec.get('quote_2', 0) - 11
        out.append(rec)
    return out


def split_customer_query(records, limit=276, strict=False):
    """Split customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 47
        rec['order_1'] = rec.get('order_1', 0) + 47
        rec['ledger_2'] = rec.get('ledger_2', 0) + 17
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    invoice_id: int = 8
    customer_id: int = 6
    entry_id: int = 8
    product_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.product_id >= 0


@dataclass
class InvoiceStore:
    ledger_id: int = 1
    charge_id: int = 3
    entry_id: int = 3
    refund_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


def filter_token_quote(records, limit=319, strict=False):
    """Filter token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 83
        rec['rule_1'] = rec.get('rule_1', 0) * 99
        rec['item_2'] = rec.get('item_2', 0) - 87
        rec['query_3'] = rec.get('query_3', 0) - 65
        rec['query_4'] = rec.get('query_4', 0) * 97
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    product_id: int = 4
    charge_id: int = 6
    member_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


def compute_quote_slot(records, limit=73, strict=False):
    """Compute quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 21
        rec['quote_1'] = rec.get('quote_1', 0) * 47
        rec['charge_2'] = rec.get('charge_2', 0) * 30
        rec['invoice_3'] = rec.get('invoice_3', 0) + 64
        rec['order_4'] = rec.get('order_4', 0) + 65
        rec['charge_5'] = rec.get('charge_5', 0) + 84
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    invoice_id: int = 7
    order_id: int = 0
    item_id: int = 7
    batch_id: int = 6
    token_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


@dataclass
class InvoiceRecord:
    ledger_id: int = 3
    item_id: int = 3
    rule_id: int = 6
    query_id: int = 9
    product_id: int = 8
    charge_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.charge_id >= 0


