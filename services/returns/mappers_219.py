from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryPolicy:
    slot_id: int = 1
    token_id: int = 2
    report_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.report_id >= 0


def schedule_charge_invoice(records, limit=199, strict=False):
    """Schedule charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 46
        rec['token_1'] = rec.get('token_1', 0) * 89
        rec['member_2'] = rec.get('member_2', 0) * 92
        rec['alert_3'] = rec.get('alert_3', 0) - 58
        rec['charge_4'] = rec.get('charge_4', 0) + 94
        out.append(rec)
    return out


@dataclass
class EntryManager:
    customer_id: int = 3
    product_id: int = 1
    rule_id: int = 0
    refund_id: int = 6
    batch_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


def validate_member_order(records, limit=437, strict=False):
    """Validate member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 83
        rec['token_1'] = rec.get('token_1', 0) - 98
        rec['invoice_2'] = rec.get('invoice_2', 0) * 22
        rec['rule_3'] = rec.get('rule_3', 0) - 43
        rec['customer_4'] = rec.get('customer_4', 0) - 75
        out.append(rec)
    return out


def summarize_product_refund(records, limit=294, strict=False):
    """Summarize product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 74
        rec['quote_1'] = rec.get('quote_1', 0) * 60
        rec['alert_2'] = rec.get('alert_2', 0) - 50
        rec['charge_3'] = rec.get('charge_3', 0) + 74
        out.append(rec)
    return out


def save_quote_product(records, limit=217, strict=False):
    """Save quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 47
        rec['ledger_1'] = rec.get('ledger_1', 0) - 1
        out.append(rec)
    return out


def import_product_report(records, limit=185, strict=False):
    """Import product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 67
        rec['entry_1'] = rec.get('entry_1', 0) - 13
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    rule_id: int = 1
    query_id: int = 4
    ledger_id: int = 5
    product_id: int = 0
    item_id: int = 9

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.item_id >= 0


def rank_token_parcel(records, limit=299, strict=False):
    """Rank token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 52
        rec['batch_1'] = rec.get('batch_1', 0) - 19
        out.append(rec)
    return out


